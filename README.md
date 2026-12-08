# مكتبة tgcodes للغة APL

مكتبة tgcodes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tgcodes`.

## التثبيت

```
عمار مكتبة تحميل tgcodes
```

أو من داخل مشروعك:

```apl
استورد tgcodes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tgcodes`، فلازم تكون متسطبة:

```
pip install tgcodes
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تجكوديس_تجكتيبيس_اوث_فيا_باراميتير` | `tgcodes.tgctypes.AuthViaParameter` | دالة |
| `تجكوديس_تجكتيبيس_اوث_فيا_هيدير` | `tgcodes.tgctypes.AuthViaHeader` | دالة |
| `تجكوديس_تجكتيبيس_ديليفيري_ستاتوس` | `tgcodes.tgctypes.DeliveryStatus` | دالة |
| `تجكوديس_تجكتيبيس_ريكويست_ستاتوس` | `tgcodes.tgctypes.RequestStatus` | دالة |
| `تجكوديس_تجكتيبيس_فيريفيكاتيون_ستاتوس` | `tgcodes.tgctypes.VerificationStatus` | دالة |
| `تجكوديس_تجكوديسكور_TG_كوديس_ماناجير` | `tgcodes.tgcodescore.TGCodesManager` | دالة |
| `تجكوديس_تجكوديسكور_TG_كوديس_ماناجير_تشيك_سيند_ابيليتي` | `tgcodes.tgcodescore.TGCodesManager.checkSendAbility` | دالة |
| `تجكوديس_تجكوديسكور_TG_كوديس_ماناجير_تشيك_فيريفيكاتيون_ستاتوس` | `tgcodes.tgcodescore.TGCodesManager.checkVerificationStatus` | دالة |
| `تجكوديس_تجكوديسكور_TG_كوديس_ماناجير_ريفوك_فيريفيكاتيون_ميساج` | `tgcodes.tgcodescore.TGCodesManager.revokeVerificationMessage` | دالة |
| `تجكوديس_تجكوديسكور_TG_كوديس_ماناجير_سيند_فيريفيكاتيون_ميساج` | `tgcodes.tgcodescore.TGCodesManager.sendVerificationMessage` | دالة |
