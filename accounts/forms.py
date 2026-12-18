from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm
from django.contrib.auth.password_validation import validate_password
from .models import Learner, Teacher, User


SUBJECT_CHOICES = [
    ("Python Programming", "Python Programming"),
    ("Mathematics", "Mathematics"),
]

GRADE_LEVEL_CHOICES = [
    ("High School - Grade 11", "High School - Grade 11"),
    ("High School - Grade 12", "High School - Grade 12"),
    ("Undergraduate - Year 1", "Undergraduate - Year 1"),
    ("Undergraduate - Year 2", "Undergraduate - Year 2"),
    ("Undergraduate - Year 3", "Undergraduate - Year 3"),
    ("Undergraduate - Year 4", "Undergraduate - Year 4"),
]


REGISTER_ROLE_CHOICES = [
    (User.ROLE_LEARNER, "Learner / Student"),
    (User.ROLE_TEACHER, "Teacher"),
]


class LearnerRegistrationForm(forms.Form):
    """Open registration form allowing anyone with any email to register as a Learner or Teacher."""

    role = forms.ChoiceField(
        choices=REGISTER_ROLE_CHOICES,
        required=False,
        initial=User.ROLE_LEARNER,
        label="Register As",
        widget=forms.Select(attrs={"class": "form-select", "id": "id_register_role"}),
    )
    name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter full name"}),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "you@example.com"}),
    )
    subject = forms.ChoiceField(
        choices=SUBJECT_CHOICES,
        required=False,
        initial="Python Programming",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    grade_level = forms.ChoiceField(
        choices=GRADE_LEVEL_CHOICES,
        required=False,
        initial="Undergraduate - Year 2",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    department = forms.CharField(
        max_length=120,
        required=False,
        initial="Computer Science and Engineering",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Department (for teachers)"}),
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Create a password"}),
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Confirm your password"}),
    )

    def clean_role(self):
        role = (self.cleaned_data.get("role") or "").strip()
        if role not in (User.ROLE_LEARNER, User.ROLE_TEACHER):
            return User.ROLE_LEARNER
        return role

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("An account with this email address already exists.")
        return email

    def clean(self):
        cleaned = super().clean()
        password = cleaned.get("password")
        confirm = cleaned.get("confirm_password")
        if password and confirm and password != confirm:
            self.add_error("confirm_password", "Passwords do not match.")
        if password:
            validate_password(password)
        return cleaned

    def save(self):
        data = self.cleaned_data
        email = data["email"]
        role = data.get("role") or User.ROLE_LEARNER
        full_name = data["name"].strip()

        user = User.objects.create_user(
            username=email,
            email=email,
            password=data["password"],
            role=role,
            full_name=full_name,
        )
        if role == User.ROLE_TEACHER:
            profile = Teacher.objects.create(
                user=user,
                name=full_name,
                email=email,
                department=(data.get("department") or "Computer Science and Engineering").strip(),
                role="Instructor",
            )
        else:
            profile = Learner.objects.create(
                user=user,
                name=full_name,
                email=email,
                subject=data.get("subject") or "Python Programming",
                grade_level=data.get("grade_level") or "Undergraduate - Year 2",
            )
        return user, profile


class EmailLoginForm(forms.Form):
    """Login form authenticating via email and password."""

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "name@example.com"}),
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Enter password"}),
    )

    def clean(self):
        cleaned = super().clean()
        email = cleaned.get("email", "").strip().lower()
        password = cleaned.get("password")
        if email and password:
            user = authenticate(username=email, password=password)
            if user is None:
                raise forms.ValidationError("Invalid email or password. Please try again.")
            if not user.is_active:
                raise forms.ValidationError("This account has been deactivated.")
            cleaned["user"] = user
        return cleaned


class StyledPasswordResetForm(PasswordResetForm):
    email = forms.EmailField(
        max_length=254,
        widget=forms.EmailInput(
            attrs={"class": "form-control", "autocomplete": "email", "placeholder": "Enter registered email"}
        ),
    )


class StyledSetPasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(
        label="New password",
        widget=forms.PasswordInput(attrs={"class": "form-control", "autocomplete": "new-password"}),
    )
    new_password2 = forms.CharField(
        label="Confirm new password",
        widget=forms.PasswordInput(attrs={"class": "form-control", "autocomplete": "new-password"}),
    )
