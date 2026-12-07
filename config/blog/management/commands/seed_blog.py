from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify

from blog.models import Author, Category, Comment, Post, Tag


class Command(BaseCommand):
    help = "Seed sample categories, tags, authors, posts (including hero posts), and nested comments."

    def handle(self, *args, **options):
        now = timezone.now()

        # 1. Categories
        categories_data = [
            ("کسب‌وکار", "business"),
            ("فناوری", "technology"),
            ("سبک زندگی", "lifestyle"),
            ("سرگرمی", "entertainment"),
            ("جامعه", "society"),
            ("ورزش", "sports"),
        ]
        categories = {}
        for name, slug in categories_data:
            cat, _ = Category.objects.get_or_create(
                slug=slug,
                defaults={"name": name},
            )
            categories[slug] = cat

        # 2. Tags
        tag_names = [
            "توسعه وب",
            "عملکرد",
            "روش‌های برتر",
            "روندها",
            "2025",
            "سبک زندگی",
            "فناوری",
        ]
        tags = {}
        for name in tag_names:
            t_slug = slugify(name, allow_unicode=True)
            tag, _ = Tag.objects.get_or_create(
                slug=t_slug,
                defaults={"name": name},
            )
            tags[name] = tag

        # 3. Authors
        authors_data = [
            ("michael-chen", "مایکل چن", "توسعه‌دهنده ارشد وب"),
            ("maria-doe", "ماریا دو", "نویسنده سبک زندگی"),
            ("alisa-meyer", "آلیسا مایر", "تحلیلگر محصولات"),
            ("mark-dover", "مارک داور", "نویسنده فناوری"),
        ]
        authors = {}
        for key, name, role in authors_data:
            author, _ = Author.objects.update_or_create(
                name=name,
                defaults={"role": role},
            )
            authors[key] = author

        # 4. Posts (5 hero posts: 1 main + 4 side, plus extra posts for pagination)
        sample_content = """
            <p>
              در این نوشته مروری کاربردی بر نکات کلیدی، تجربه‌های واقعی و بهترین روش‌های اجرایی داریم تا تصمیم‌گیری دقیق‌تر و سریع‌تری انجام دهید.
            </p>
            <h2>نکات کلیدی و اجرایی</h2>
            <p>
              تمرکز بر کیفیت، سادگی و تجربه کاربری پایدار همیشه بهترین نتیجه را در پروژه‌ها و انتخاب‌های روزمره رقم می‌زند.
            </p>
            <ul>
              <li>بررسی نیازهای واقعی پیش از شروع</li>
              <li>اولویت‌دهی به سادگی و قابلیت نگهداری</li>
              <li>سنجش مداوم عملکرد و بازخورد کاربران</li>
            </ul>
            <blockquote>
              <p>«انتخاب آگاهانه و ساختارمند، مسیر رشد پایدار را هموار می‌کند.»</p>
              <cite>تحریریه هیدرولاله‌زار</cite>
            </blockquote>
        """

        posts_data = [
            {
                "slug": "smart-buying-guide",
                "title": "چطور خریدی آگاهانه‌تر و متناسب با نیازمان داشته باشیم؟",
                "author": authors["michael-chen"],
                "category": categories["business"],
                "lead": "پیش از خرید، نیازها و اولویت‌های خود را مشخص کنید. مقایسه ویژگی‌ها و توجه به کیفیت کمک می‌کند انتخابی مناسب‌تر و ماندگارتر داشته باشید.",
                "content": sample_content,
                "reading_time": 6,
                "is_featured": True,
                "is_published": True,
                "published_at": now - timedelta(days=1),
                "tags": ["روش‌های برتر", "روندها", "2025"],
            },
            {
                "slug": "clothing-style-choice",
                "title": "چطور انتخاب لباس مناسب، استایل شخصی ما را شکل می‌دهد؟",
                "author": authors["maria-doe"],
                "category": categories["entertainment"],
                "lead": "انتخاب هوشمندانه پوشش به هماهنگی فرم، رنگ و موقعیت بستگی دارد و هویت بصری شما را تقویت می‌کند.",
                "content": sample_content,
                "reading_time": 4,
                "is_featured": True,
                "is_published": True,
                "published_at": now - timedelta(days=2),
                "tags": ["سبک زندگی", "روش‌های برتر"],
            },
            {
                "slug": "everyday-practical-tech",
                "title": "فناوری‌های کاربردی که زندگی روزمره را ساده‌تر می‌کنند",
                "author": authors["mark-dover"],
                "category": categories["technology"],
                "lead": "ابزارها و سرویس‌های مدرن با خودکارسازی کارهای تکراری، زمان بیشتری برای کارهای خلاقانه فراهم می‌کنند.",
                "content": sample_content,
                "reading_time": 5,
                "is_featured": True,
                "is_published": True,
                "published_at": now - timedelta(days=3),
                "tags": ["فناوری", "روندها", "2025"],
            },
            {
                "slug": "smart-products-trends",
                "title": "نگاهی به روندهای تازه فناوری و محصولات هوشمند",
                "author": authors["alisa-meyer"],
                "category": categories["technology"],
                "lead": "محصولات هوشمند جدید با مصرف انرژی بهینه‌تر و یکپارچگی بیشتر در حال تغییر استانداردهای بازار هستند.",
                "content": sample_content,
                "reading_time": 5,
                "is_featured": True,
                "is_published": True,
                "published_at": now - timedelta(days=4),
                "tags": ["فناوری", "عملکرد", "2025"],
            },
            {
                "slug": "balanced-lifestyle-tips",
                "title": "چند پیشنهاد ساده برای ساختن یک سبک زندگی متعادل",
                "author": authors["maria-doe"],
                "category": categories["lifestyle"],
                "lead": "عادت‌های کوچک روزانه در خواب، کار و استراحت به مرور تعادل ذهنی و جسمی پایداری ایجاد می‌کنند.",
                "content": sample_content,
                "reading_time": 4,
                "is_featured": True,
                "is_published": True,
                "published_at": now - timedelta(days=5),
                "tags": ["سبک زندگی", "روش‌های برتر"],
            },
            {
                "slug": "modern-web-development-2025",
                "title": "توسعه وب مدرن: روش‌های برتر و روندهای پیش رو در سال ۲۰۲۵",
                "author": authors["michael-chen"],
                "category": categories["technology"],
                "lead": "دنیای توسعه وب با سرعتی چشمگیر در حال تغییر است. فناوری‌ها، چارچوب‌ها و روش‌های تازه، شیوه ساخت برنامه‌های وب امروزی را دگرگون می‌کنند.",
                "content": sample_content,
                "reading_time": 6,
                "is_featured": False,
                "is_published": True,
                "published_at": now - timedelta(days=6),
                "tags": ["توسعه وب", "عملکرد", "روش‌های برتر", "روندها", "2025"],
            },
            {
                "slug": "choosing-daily-footwear",
                "title": "چطور کفش مناسب برای فعالیت روزانه انتخاب کنیم؟",
                "author": authors["alisa-meyer"],
                "category": categories["sports"],
                "lead": "راحتی کفش در طول روز مستقیماً بر سلامت پا، زانو و کمر اثر می‌گذارد.",
                "content": sample_content,
                "reading_time": 5,
                "is_featured": False,
                "is_published": True,
                "published_at": now - timedelta(days=7),
                "tags": ["سبک زندگی", "عملکرد"],
            },
            {
                "slug": "desk-and-home-accessories",
                "title": "لوازم جانبی کاربردی برای صفحه اصلی و محل کار",
                "author": authors["mark-dover"],
                "category": categories["entertainment"],
                "lead": "نظم میز کار و انتخاب تجهیزات ارگونومیک، تمرکز و بهره‌وری روزانه را افزایش می‌دهد.",
                "content": sample_content,
                "reading_time": 4,
                "is_featured": False,
                "is_published": True,
                "published_at": now - timedelta(days=8),
                "tags": ["فناوری", "روش‌های برتر"],
            },
            {
                "slug": "leather-care-guide",
                "title": "چند راه ساده برای مراقبت بهتر از محصولات چرمی",
                "author": authors["maria-doe"],
                "category": categories["sports"],
                "lead": "نگهداری اصولی از چرم طبیعی مانع خشکی و ترک‌خوردگی شده و عمر محصول را چند برابر می‌کند.",
                "content": sample_content,
                "reading_time": 3,
                "is_featured": False,
                "is_published": True,
                "published_at": now - timedelta(days=9),
                "tags": ["سبک زندگی", "روش‌های برتر"],
            },
            {
                "slug": "finding-quality-products",
                "title": "چطور محصول باکیفیت را از میان گزینه‌های مختلف پیدا کنیم؟",
                "author": authors["michael-chen"],
                "category": categories["society"],
                "lead": "بررسی مشخصات فنی، تجربه کاربران و شفافیت فروشنده به شما کمک می‌کند گزینه مطمئن‌تری انتخاب کنید.",
                "content": sample_content,
                "reading_time": 5,
                "is_featured": False,
                "is_published": True,
                "published_at": now - timedelta(days=10),
                "tags": ["روش‌های برتر", "روندها"],
            },
            {
                "slug": "gift-ideas-occasions",
                "title": "ایده‌هایی برای هدیه دادن در مناسبت‌های مختلف",
                "author": authors["maria-doe"],
                "category": categories["entertainment"],
                "lead": "بهترین هدیه‌ها آن‌هایی هستند که با علایق و نیازهای واقعی مخاطب هماهنگ باشند.",
                "content": sample_content,
                "reading_time": 4,
                "is_featured": False,
                "is_published": True,
                "published_at": now - timedelta(days=11),
                "tags": ["سبک زندگی", "2025"],
            },
            {
                "slug": "draft-upcoming-article",
                "title": "پیش‌نویس مقاله آینده (منتشرنشده)",
                "author": authors["michael-chen"],
                "category": categories["technology"],
                "lead": "این مقاله به صورت پیش‌نویس باقی می‌ماند تا نمایش فیلتر انتشار بررسی شود.",
                "content": sample_content,
                "reading_time": 3,
                "is_featured": False,
                "is_published": False,
                "published_at": None,
                "tags": ["توسعه وب"],
            },
        ]

        created_posts = {}
        for item in posts_data:
            post_tags = item.pop("tags")
            post, _ = Post.objects.update_or_create(
                slug=item["slug"],
                defaults=item,
            )
            post.tags.set([tags[t] for t in post_tags if t in tags])
            created_posts[post.slug] = post

        # 5. Comments & Nested Replies on the main detail post
        detail_post = created_posts["smart-buying-guide"]

        c1, _ = Comment.objects.get_or_create(
            post=detail_post,
            parent=None,
            name="توماس اندرسون",
            email="thomas@example.com",
            defaults={
                "website": "https://example.com",
                "comment": "مقاله بسیار کاربردی و روان بود؛ به‌ویژه بخش مربوط به اولویت‌بندی نیازها.",
                "likes_count": 24,
                "is_approved": True,
            },
        )

        Comment.objects.get_or_create(
            post=detail_post,
            parent=c1,
            name="ماریا رودریگز",
            email="maria@example.com",
            defaults={
                "comment": "کاملاً موافقم، همین کار ساده جلوی بسیاری از خریدهای عجولانه را می‌گیرد.",
                "likes_count": 8,
                "is_approved": True,
            },
        )

        Comment.objects.get_or_create(
            post=detail_post,
            parent=c1,
            name="الکس چن",
            email="alex@example.com",
            defaults={
                "comment": "ممنون از جمع‌بندی دقیق و شفاف.",
                "likes_count": 5,
                "is_approved": True,
            },
        )

        Comment.objects.get_or_create(
            post=detail_post,
            parent=None,
            name="امیلی واتسون",
            email="emily@example.com",
            defaults={
                "comment": "منتظر مطالب بعدی در همین دسته‌بندی هستم.",
                "likes_count": 15,
                "is_approved": True,
            },
        )

        # Unapproved comment to test moderation queue
        Comment.objects.get_or_create(
            post=detail_post,
            parent=None,
            name="کاربر در انتظار تأیید",
            email="pending@example.com",
            defaults={
                "comment": "این دیدگاه آزمایشی برای بررسی وضعیت is_approved=False ثبت شده است.",
                "likes_count": 0,
                "is_approved": False,
            },
        )

        self.stdout.write(self.style.SUCCESS("Successfully seeded test blog data."))
