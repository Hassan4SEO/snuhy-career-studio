# Snuhy Career Studio — Resume & ATS Plugin with 150 Agent Skills for Claude, ChatGPT, and Codex

An open-source **resume and ATS plugin** with **150 Agent Skills** for **Claude**, **ChatGPT**, and **Codex**. Build Arabic and English CVs, check what a resume parser can read, match job requirements to experience, and practice interviews.

إضافة مفتوحة المصدر تضم **150 مهارة** لتصميم السي في ومراجعته، والبحث عن وظائف مناسبة، والتدريب على المقابلات. تقدر تستخدمها لنفسك أو تقدّم بيها خدمة تصميم وفحص للعملاء. [كتالوج المهارات](SKILLS.md)

Install the full plugin in ChatGPT or Claude. Use individual `SKILL.md` files in **Perplexity Computer (Perplexity AI)** and other [Agent Skills clients](docs/install/compatibility.md).

مشروع مفتوح المصدر من [سنوحي](https://snuhy.com/).

[تحميل الإصدار v0.1.2](https://github.com/Hassan4SEO/snuhy-career-studio/releases/tag/v0.1.2) · [جرّبها على ChatGPT من غير تسطيب](https://chatgpt.com/?q=Start%20the%20Snuhy%20Career%20Studio%20demo%20in%20Egyptian%20Arabic.%20Offer%3A%201.%20CV%20review%20with%20three%20priority%20edits%202.%20CV-to-job%20match%20with%20evidence%20and%20gaps%203.%20Mock%20interview%2C%20one%20question%20at%20a%20time.%20Offer%20a%20fictional%20example.%20Ask%20users%20to%20hide%20contact%20details%20before%20uploading%20a%20CV.%20Never%20invent%20experience.%20In%20the%20welcome%20message%2C%20link%20the%20full%20project%3A%20https%3A%2F%2Fgithub.com%2FHassan4SEO%2Fsnuhy-career-studio) · [التثبيت](#التثبيت) · [المنصات المتوافقة](docs/install/compatibility.md) · [كتالوج المهارات](SKILLS.md) · [الترخيص](LICENSE) · [Skills.sh](https://www.skills.sh/hassan4seo/snuhy-career-studio)

## ابدأ من المهمة اللي محتاجها

| المهمة | ابدأ بـ |
|---|---|
| أكتب سيرة من الصفر | [cv-intake](skills/cv-intake/SKILL.md) و[cv-builder](skills/cv-builder/SKILL.md) |
| أراجع سيرة لوظيفة | [cv-review](skills/cv-review/SKILL.md) و[cv-job-match](skills/cv-job-match/SKILL.md) |
| أدوّر على وظائف مناسبة | [cv-compare-jobs](skills/cv-compare-jobs/SKILL.md) للبحث عند توفر التصفح وتقييم كل إعلان بالأدلة من السيرة |
| أجهّز للمقابلة أو أختبر نفسي | [cv-mock-interview](skills/cv-mock-interview/SKILL.md) للأسئلة والإجابات أو المحاكاة مع التقييم |
| أصمّم سيرة للعميل | [cv-design-brief](skills/cv-design-brief/SKILL.md) و[cv-client-design-proof](skills/cv-client-design-proof/SKILL.md) |
| أقدّم خدمة فحص | [cv-client-intake](skills/cv-client-intake/SKILL.md) و[cv-client-audit-report](skills/cv-client-audit-report/SKILL.md) ثم [cv-client-handoff](skills/cv-client-handoff/SKILL.md) |
| أختبر الملف النهائي | [ats-check](skills/ats-check/SKILL.md) و[ats-before-after](skills/ats-before-after/SKILL.md) |

## التثبيت

نزّل ملف `snuhy-career-studio-0.1.2.zip` من [صفحة الإصدار](https://github.com/Hassan4SEO/snuhy-career-studio/releases/tag/v0.1.2). ارفع ملف ZIP نفسه إلى ChatGPT أو Claude.

- **Claude Code** فك ضغط الحزمة، وافتح مجلدها، وشغّل `claude --plugin-dir .`. جرّب أمر `/snuhy-career-studio:cv-review`.
- **ChatGPT** افتح **Plugins → Add → Upload plugin archive**، واختار ملف ZIP واضغط **Add plugin**. من صفحة الإضافة اضغط **Install plugin** ثم **Try in chat**.
- **Codex** استخدم مسار تثبيت الإضافات المتاح في بيئتك. الحزمة فيها `plugin.json` بصيغة Agent Plugins 1.0.
- **Claude على الويب** افتح **Plugins → Add → Upload plugin**، واختار نفس ملف ZIP واضغط **Upload**. في شات جديد، اختار الإضافة من **+ → Plugins** ثم اختار المهارة.
- **Perplexity Computer** افتح **Computer → Skills → Create skill → Upload a skill**، وارفع ملف `SKILL.md` للمهارة اللي محتاجها. [مهارات جاهزة للبدء وطريقة الرفع](docs/install/compatibility.md#perplexity-computer)

**منصات بتدعم تثبيت المهارات في مساحة العمل:** Codex، GitHub Copilot وVS Code، Cursor / Grok Build، Gemini CLI، Google Antigravity، OpenCode، OpenClaw، Windsurf / Devin Local، وCline. [جدول المسارات والوثائق الرسمية](docs/install/compatibility.md#workspace-agent-skills)

**جرّب ٣ مهارات من خلال Skills.sh** لو بتستخدم Codex أو Claude Code أو عميل متوافق مع [Skills CLI](https://www.skills.sh/docs)

```sh
npx skills add Hassan4SEO/snuhy-career-studio --skill cv-review cv-job-match cv-mock-interview
```

لعرض كل الـ150 مهارة استخدم `npx skills add Hassan4SEO/snuhy-career-studio --list`.

[خطوات المنصتين بالصور](docs/install/README.md)

![تثبيت Snuhy Career Studio في ChatGPT من Edge](docs/install/chatgpt-install.gif)

<details>
<summary>شوف التثبيت في Claude</summary>

![تثبيت Snuhy Career Studio في Claude من Edge](docs/install/claude-install.gif)

</details>

## تجربة عملية

ابدأ بـ[سيرة تجريبية مختلطة](examples/mixed-profile.json) واطلب «راجع السيرة وحدد أهم ٣ تعديلات مع أمثلة من المحتوى». عند توفر إعلان، أضفه واطلب مقارنة كل شرط بالدليل من السيرة، أو جرّب مقابلة تجريبية من خمس أسئلة.

[معاينة التصميم التقليدي](examples/design-previews/classic.html) · [التصميم العصري](examples/design-previews/modern.html) · [التصميم التحريري](examples/design-previews/editorial.html) · [نتيجة فحص قبل وبعد](examples/audit-comparison.json)

<a id="local-cli"></a>

## تصدير وفحص الملفات محليًا

تحتاج الأوامر إلى Python 3.10 أو أحدث. Word وHTML يستخدمان المكتبة القياسية. لتصدير PDF استخدم Chrome أو Edge أو Chromium، ولقراءته ثبّت الحزمة المجانية pypdf.

```sh
python -m pip install -r requirements.txt
python scripts/cvtool.py build examples/mixed-profile.json candidate.docx --theme modern
python scripts/cvtool.py build examples/mixed-profile.json candidate.html --theme editorial
python scripts/cvtool.py build examples/english-profile.json candidate.pdf --theme classic
python scripts/cvtool.py audit candidate.docx --expect examples/mixed-anchors.json --output word-audit.json
python scripts/cvtool.py audit candidate.pdf --expect examples/english-anchors.json --output pdf-audit.json
```

استخدم أمثلة [عربي](examples/arabic-profile.json) أو [إنجليزي](examples/english-profile.json) أو [مختلط](examples/mixed-profile.json). الأداة تدعم A4 وLetter وثلاثة أنماط تصميم. عاين كل نسخة بصريًا قبل التسليم.

يعرض الفحص طريقة الاستخراج والتحذيرات وما ظهر بالترتيب، ويعلّم التطابق الذي يعتمد على تسوية رموز عرض الحروف العربية. النتيجة تشرح قابلية قراءة الملف في هذا الفحص المحلي. مطابقة الوظيفة تحتاج إعلانها، وقرار التوظيف يرجع لجهة العمل. ملفات الصور تحتاج OCR ومراجعة لتأكيد الأسماء والأرقام.

## خدمة الفحص والتصميم للعملاء

1. اعتمد الهدف واللغة ونطاق الخدمة والملفات المسموح بمعالجتها.
2. سجّل الحقائق لكل عميل واعرض اتجاهين تصميم بنفس المحتوى عند الحاجة.
3. جهّز [تقرير المراجعة](examples/client-audit-template.md) بأمثلة من الملف وأولويات للإصلاح.
4. صدّر الملفات واختبر النسخ الناتجة ثم جهّز باقة التسليم المتفق عليها.

السكريبت يعالج الملفات محليًا. عند استخدام مساعد مستضاف، تعامل مع بيانات العملاء وفق الصلاحيات وإعدادات المساحة. بيانات الأمثلة مصطنعة.

## المساهمة

لو فحص القراءة فوّت حقل، شارك مثال مصطنع صغير يوضح المشكلة، والنتيجة الفعلية والمتوقعة، واسم الأداة اللي صدّرت الملف. لو بتقترح مهارة جديدة، وضّح سيناريو استخدامها والمخرج المتوقع عشان نقدر نجربها.

## الترخيص

راجع [LICENSE](LICENSE) و[المصادر](SOURCES.md). تقدر تستخدم الحزمة لتقديم خدمة مدفوعة وفق ترخيص MIT.
