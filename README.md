# مكتبة البرمجة الشاملة — نسخة PWA جاهزة للنشر الفوري

تعمل هذه النسخة برابط `https://` واحد تشاركه في بايو Instagram أو Facebook، وبعد أول زيارة يفتحها الزائر على هاتفه حتى **بدون إنترنت**.

## محتويات الحزمة
- `index.html` — الصفحة الرئيسية الكاملة (مُحدّثة بجميع إصلاحات الجوال وA–H).
- `manifest.json` — إعدادات تطبيق الويب (RTL، اللغة العربية، الألوان، الأيقونة).
- `sw.js` — Service Worker للتخزين المحلي والعمل أوفلاين بعد أول زيارة.
- `icon.svg` — أيقونة التطبيق للشاشة الرئيسية.

## طريقة النشر (دقيقتان مجاناً)

### 1) GitHub Pages (الأفضل لرابط دائم)
1. أنشئ مستودعاً عاماً على GitHub (مثلاً `programming-library`).
2. ارفع الملفات الأربعة (`index.html`, `manifest.json`, `sw.js`, `icon.svg`) في الجذر الرئيسي للمستودع.
3. ادخل إلى **Settings → Pages → Build and deployment** واختر `Deploy from a branch` ثم الفرع `main` والمجلد `/ (root)` ثم اضغط **Save**.
4. خلال دقيقة سيعطيك GitHub رابطك الدائم مثل:
   `https://karimnnour920501-blip.github.io/programming-library/`

### 2) Netlify Drop أو Cloudflare Pages
- فك ضغط هذا الملف واسحب المجلد مباشرة إلى صفحة **Netlify Drop** أو **Cloudflare Pages** لتحصل على رابط `https://` فوراً.

## تحديث النسخة مستقبلاً
عند تعديل `index.html`، غيّر رقم الإصدار داخل `sw.js` (مثلاً من `bw-library-v1` إلى `bw-library-v2`) ليصل التحديث تلقائياً لجميع الزوار.
