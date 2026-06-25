from django.shortcuts import render, redirect
from .forms import RegisterForm
from .models import FaceProfile
from .face_utils import get_face_embedding
import tempfile


def home(request):
    return render(request, 'home.html')


def register(request):

    form = RegisterForm()

    if request.method == "POST":

        form = RegisterForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            uploaded_image = request.FILES['face_image']

            # Save temporarily
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix='.jpg'
            ) as temp:

                for chunk in uploaded_image.chunks():
                    temp.write(chunk)

                temp_path = temp.name

            # Generate embedding
            embedding, error = get_face_embedding(
                temp_path
            )

            print("Embedding:", embedding)
            print("Error:", error)

            # Validation failed
            if error:
                return render(
                    request,
                    'accounts/register.html',
                    {
                        'form': form,
                        'error': error
                    }
                )

            # Create user
            user = form.save(
                commit=False
            )

            user.set_password(
                form.cleaned_data['password']
            )

            user.save()

            # Create face profile
            profile = FaceProfile.objects.create(
                user=user,
                face_image=uploaded_image,
                face_embedding=embedding
            )

            print(
                "Saved Embedding Length:",
                len(profile.face_embedding)
            )

            return redirect('home')

    return render(
        request,
        'accounts/register.html',
        {
            'form': form
        }
    )