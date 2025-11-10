import os
import json

from django.contrib import messages
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from google import genai
from dotenv import load_dotenv

from .models import Conversation, Message

load_dotenv()

client = genai.Client(api_key=os.environ.get('GEMINI_API_KEY', 'YOUR_API_KEY_HERE'))


def _style_form(form):
    base_classes = 'w-full rounded-xl border border-white/10 bg-[#202123] px-4 py-3 text-sm text-gray-100 placeholder:text-gray-500 focus:border-white/30 focus:outline-none focus:ring-2 focus:ring-[#19C37D]'
    for name, field in form.fields.items():
        attrs = field.widget.attrs
        attrs.setdefault('class', base_classes)
        attrs.setdefault('placeholder', field.label)
        if name == 'password1':
            attrs.setdefault('autocomplete', 'new-password')
        elif name == 'password2':
            attrs.setdefault('autocomplete', 'new-password')
        elif name == 'username':
            attrs.setdefault('autocomplete', 'username')
        elif name == 'password':
            attrs.setdefault('autocomplete', 'current-password')


@login_required
def index(request):
    conversation_id = request.GET.get('session')
    conversations = Conversation.objects.filter(user=request.user).order_by('-updated_at')

    if not conversations.exists():
        new_conversation = Conversation.objects.create(user=request.user, title='New chat')
        return redirect(f"{reverse('index')}?session={new_conversation.pk}")

    if conversation_id:
        active_conversation = get_object_or_404(conversations, pk=conversation_id)
    else:
        active_conversation = conversations.first()

    conversation_messages = active_conversation.messages.order_by('created_at')

    context = {
        'conversations': conversations,
        'selected_conversation': active_conversation,
        'conversation_messages': conversation_messages,
    }

    return render(request, 'chat.html', context)


def chat_view(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)

    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '')
            conversation_id = data.get('conversation_id')

            if not user_message:
                return JsonResponse({'error': 'No message provided'}, status=400)
            if not conversation_id:
                return JsonResponse({'error': 'Conversation id required'}, status=400)

            conversation = Conversation.objects.filter(id=conversation_id, user=request.user).first()
            if not conversation:
                return JsonResponse({'error': 'Conversation not found'}, status=404)

            Message.objects.create(
                conversation=conversation,
                sender=Message.USER,
                content=user_message,
            )

            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=user_message
            )
            assistant_text = getattr(response, 'text', None) or 'No response received.'

            Message.objects.create(
                conversation=conversation,
                sender=Message.ASSISTANT,
                content=assistant_text,
            )

            update_fields = ['updated_at']
            title_was_updated = False
            if not conversation.title or conversation.title.strip().lower() == 'new chat':
                first_line = user_message.strip().splitlines()[0] if user_message else 'New chat'
                conversation.title = (first_line[:60] + '…') if len(first_line) > 60 else first_line or 'New chat'
                update_fields.append('title')
                title_was_updated = True

            conversation.updated_at = timezone.now()
            conversation.save(update_fields=update_fields)

            return JsonResponse({
                'response': assistant_text,
                'conversation_id': conversation.id,
                'conversation_title': conversation.title,
                'title_updated': title_was_updated,
            })
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Only POST requests are allowed'}, status=405)


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        _style_form(form)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, 'Welcome to the chatbot!')
            return redirect('index')
    else:
        form = UserCreationForm()
        _style_form(form)

    return render(request, 'auth/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')

    form = AuthenticationForm(request, data=request.POST or None)
    _style_form(form)

    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        auth_login(request, user)
        messages.success(request, 'Logged in successfully.')
        redirect_to = request.POST.get('next') or request.GET.get('next') or 'index'
        return redirect(redirect_to)

    return render(request, 'auth/login.html', {'form': form})


@login_required
@require_POST
def logout_view(request):
    auth_logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('login')


@login_required
@require_POST
def new_conversation_view(request):
    conversation = Conversation.objects.create(user=request.user, title='New chat')
    return redirect(f"{reverse('index')}?session={conversation.pk}")
