from django import forms
from .models import Mahsulot

class MahsuloForm(forms.ModelForm):
    class Meta:
        model = Mahsulot
        fields = ['nomi', 'turi', 'narxi', 'soni', 'chegirma_foizi', 'tavsifi', 'sotuvda']


    def clean_nomi(self):
        nomi = self.cleaned_data.get('nomi')
        if nomi:
            lower_nomi = nomi.lower()

            taqiq_sozlar = ['admin', 'test', 'namuna']

            for soz in taqiq_sozlar:
                if soz in lower_nomi:
                    raise forms.ValidationError(f"Mahsulot nomida {soz} so'zi qatnashishi mumkin emas!")
                
            
            if Mahsulot.objects.filter(nomi__iexact=nomi).exists():
                raise forms.ValidationError("Bunday nomli mahsulot allaqachon mavjud!")
            
            return nomi
        

    def clean_chegirma_foizi(self):
        chegirma_foizi = self.cleaned_data.get('chegirma_foizi')
        if chegirma_foizi is not None and chegirma_foizi > 70:
            raise forms.ValidationError("Chegirma foizi 70 dan yuqori bo'lishi mumkin emas!")
        return chegirma_foizi
    

    def clean_tavsifi(self):
        tavsifi = self.cleaned_data.get('tavsifi', '')
        if tavsifi:
            sozlar = tavsifi.split()
            if len(sozlar) < 5:
                raise forms.ValidationError("Tavsif kiritilgan bo'lsa, unda kamida 5 ta so'z bo'lishi kerak!")
        return tavsifi
    
    def clean(self):
        cleaned_data = super().clean()
        
        nomi = cleaned_data.get('nomi', '')
        turi = cleaned_data.get('turi', '')
        narxi = cleaned_data.get('narxi')
        soni = cleaned_data.get('soni')
        chegirma_foizi = cleaned_data.get('chegirma_foizi', 0)
        tavsifi = cleaned_data.get('tavsifi', '')
        sotuvda = cleaned_data.get('sotuvda')


        if narxi and narxi > 5000000:
            cleaned_data['turi'] = "Premium"
            turi = "Premium"


        if soni == 0 and sotuvda:
            raise forms.ValidationError("Mahsulot soni 0 bo'lsa, u sotuvda bo'lishi mumkin emas!")


        if chegirma_foizi > 50 and narxi and narxi < 100000:
            raise forms.ValidationError("Chegirma 50% dan katta bo'lsa, mahsulot narxi kamida 100 000 bo'lishi kerak!")


        if turi == "Elektronika" and narxi and narxi < 500000:
            raise forms.ValidationError("Elektronika turidagi mahsulotlar narxi kamida 500 000 bo'lishi kerak!")


        if turi == "Premium" and not tavsifi:
            raise forms.ValidationError("Premium turidagi mahsulotlar uchun tavsif kiritilishi majburiy!")


        if "Pro" in nomi and narxi and narxi < 1000000:
            raise forms.ValidationError("Nomida 'Pro' so'zi bor mahsulotlar narxi kamida 1 000 000 bo'lishi kerak!")


        if sotuvda and soni is not None and soni < 5:
            raise forms.ValidationError("Sotuvdagi mahsulotning ombordagi soni kamida 5 ta bo'lishi kerak!")


        if chegirma_foizi > 0 and "aksiya" not in tavsifi.lower():
            raise forms.ValidationError("Chegirma mavjud bo'lsa, tavsifda 'aksiya' so'zi qatnashishi shart!")


        if turi == "Oziq-ovqat" and chegirma_foizi > 30:
            raise forms.ValidationError("Oziq-ovqat mahsulotlari uchun chegirma 30% dan oshmasligi kerak!")


        if turi == "Mebel" and soni is not None and soni < 2:
            raise forms.ValidationError("Mebel turidagi mahsulotlar soni kamida 2 ta bo'lishi kerak!")


        if "import" in tavsifi.lower() and narxi and narxi < 200000:
            raise forms.ValidationError("Import mahsulotlar narxi kamida 200 000 bo'lishi kerak!")

        return cleaned_data