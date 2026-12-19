
from django import forms
from django.forms import inlineformset_factory

from .models import (
    Student,
    StudentGuardian,
    StudentAcademicHistory,
    StudentMedicalInfo,
    StudentDocument,
    StudentAuthorizedPickup,
    SchoolClass,
)


# Student Personal Data

class StudentPersonalForm(forms.ModelForm):

    dateOfBirth = forms.DateField(
        required=True,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
        })
    )

    nationality = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter nationality',
        })
    )

    stateOfOrigin = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter state of origin',
        })
    )

    lga = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter LGA',
        })
    )

    residentialAddress = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Enter residential address',
        })
    )

    class Meta:
        model = Student

        fields = [
            'firstName',
            'surname',
            'middleName',
            'email',
            'gender',
            'dateOfBirth',
            'nationality',
            'stateOfOrigin',
            'lga',
            'residentialAddress',
            'passport',
            'assigned_class',
        ]

        widgets = {
            'firstName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'First name',
            }),

            'surname': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Surname',
            }),

            'middleName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Middle name (optional)',
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Student email',
            }),

            'gender': forms.Select(
                choices=[
                    ('', 'Select gender'),
                    ('Male', 'Male'),
                    ('Female', 'Female'),
                ],
                attrs={'class': 'form-control'}
            ),

            'passport': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/jpeg,image/png,image/webp',
            }),

            'assigned_class': forms.Select(attrs={
                'class': 'form-control',
            }),
        }

        labels = {
            'firstName': 'First Name',
            'surname': 'Surname',
            'middleName': 'Middle Name',
            'email': 'Student Email',
            'gender': 'Gender',
            'dateOfBirth': 'Date of Birth',
            'nationality': 'Nationality',
            'stateOfOrigin': 'State of Origin',
            'lga': 'Local Government Area',
            'residentialAddress': 'Residential Address',
            'passport': 'Passport Photograph',
            'assigned_class': 'Admission Class',
        }

    def __init__(self, *args, school=None, **kwargs):
        super().__init__(*args, **kwargs)

        # Only show classes belonging to this school.
        self.fields['assigned_class'].queryset = (
            SchoolClass.objects.filter(school=school)
            if school else SchoolClass.objects.none()
        )

    def clean_dateOfBirth(self):
        from datetime import date

        dob = self.cleaned_data['dateOfBirth']

        if dob > date.today():
            raise forms.ValidationError(
                'Date of birth cannot be in the future.'
            )

        return dob

    def clean_passport(self):
        passport = self.cleaned_data.get('passport')

        if passport:
            if passport.size > 2 * 1024 * 1024:
                raise forms.ValidationError(
                    'Passport photograph must not exceed 2MB.'
                )

        return passport


# PARENT / GUARDIAN INFORMATION

class StudentGuardianForm(forms.ModelForm):

    class Meta:
        model = StudentGuardian

        fields = [
            'full_name',
            'relationship',
            'phone_number',
            'email',
            'residential_address',
            'occupation',
            'is_primary_contact',
            'is_emergency_contact',
            'can_pick_up',
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full name',
            }),

            'relationship': forms.Select(attrs={
                'class': 'form-control',
            }),

            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone number',
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email address',
            }),

            'residential_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            }),

            'occupation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Occupation',
            }),
        }


# PREVIOUS ACADEMIC BACKGROUND

class StudentAcademicHistoryForm(forms.ModelForm):

    class Meta:
        model = StudentAcademicHistory

        fields = [
            'previous_school_name',
            'previous_school_address',
            'last_class_attended',
            'year_attended',
            'reason_for_leaving',
        ]

        widgets = {
            'previous_school_name': forms.TextInput(attrs={
                'class': 'form-control',
            }),

            'previous_school_address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            }),

            'last_class_attended': forms.TextInput(attrs={
                'class': 'form-control',
            }),

            'year_attended': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 2024/2025',
            }),

            'reason_for_leaving': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            }),
        }


# MEDICAL AND LEARNING INFORMATION

class StudentMedicalInfoForm(forms.ModelForm):

    class Meta:
        model = StudentMedicalInfo

        fields = [
            'medical_conditions',
            'allergies',
            'medication_information',
            'special_learning_needs',
            'emergency_medical_consent',
            'additional_notes',
        ]

        widgets = {
            'medical_conditions': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
            }),

            'allergies': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            }),

            'medication_information': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            }),

            'special_learning_needs': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            }),

            'additional_notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            }),
        }


# STUDENT DOCUMENTS

class StudentDocumentForm(forms.ModelForm):

    class Meta:
        model = StudentDocument

        fields = [
            'document_type',
            'document_file',
            'description',
        ]

        widgets = {
            'document_type': forms.Select(attrs={
                'class': 'form-control',
            }),

            'document_file': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
            }),
        }


# AUTHORISED PICKUP CONTACTS

class StudentAuthorizedPickupForm(forms.ModelForm):

    class Meta:
        model = StudentAuthorizedPickup

        fields = [
            'full_name',
            'relationship',
            'phone_number',
            'is_active',
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full name',
            }),

            'relationship': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Relationship to student',
            }),

            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone number',
            }),
        }


# INLINE FORMSETS

GuardianFormSet = inlineformset_factory(
    Student,
    StudentGuardian,
    form=StudentGuardianForm,
    extra=1,
    can_delete=True,
    min_num=1,
    validate_min=True,
)

AcademicHistoryFormSet = inlineformset_factory(
    Student,
    StudentAcademicHistory,
    form=StudentAcademicHistoryForm,
    extra=1,
    can_delete=True,
)

MedicalInfoFormSet = inlineformset_factory(
    Student,
    StudentMedicalInfo,
    form=StudentMedicalInfoForm,
    extra=1,
    max_num=1,
    validate_max=True,
    can_delete=False,
)

DocumentFormSet = inlineformset_factory(
    Student,
    StudentDocument,
    form=StudentDocumentForm,
    extra=1,
    can_delete=True,
)

AuthorizedPickupFormSet = inlineformset_factory(
    Student,
    StudentAuthorizedPickup,
    form=StudentAuthorizedPickupForm,
    extra=1,
    can_delete=True,
)
