# 🚀 QUICK START - HarrisoN Tech Website

## ⚡ Super Fast Setup (3 Minutes!)

### Option A: Automatic (Recommended)
```bash
cd harrison_tech
./setup.sh
```
**Done!** The script does everything automatically.

### Option B: Manual (5 Commands)
```bash
cd harrison_tech
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py shell < populate_sample_data.py
python manage.py runserver
```

---

## 🌐 Access Your Website

| What | URL |
|------|-----|
| **Homepage** | http://127.0.0.1:8000/ |
| **Admin Panel** | http://127.0.0.1:8000/admin/ |

---

## 📁 Essential Files

| File | Purpose |
|------|---------|
| **PROJECT_STRUCTURE.md** | 📖 Complete overview (READ FIRST!) |
| **README.md** | 📚 Detailed setup guide |
| **DEPLOYMENT_GUIDE.md** | 🚀 Production deployment |
| **setup.sh** | ⚡ Auto-setup script |

---

## 🎯 First 5 Things To Do

1. ✅ **Run setup** (use setup.sh or manual commands)
2. 🔐 **Login to admin** (http://127.0.0.1:8000/admin/)
3. 🖼️ **Upload logo** (Company Info section)
4. 📸 **Add images** (Services, Team, Projects)
5. ✍️ **Edit content** (Through admin panel)

---

## 📸 Where To Upload Images

| Type | Admin Section | Recommended Size |
|------|---------------|------------------|
| Logo | Company Info | 200×50px |
| Services | Services | 800×600px |
| Team | Team Members | 400×400px |
| Projects | Projects | 1200×800px |
| Testimonials | Testimonials | 200×200px |

---

## ⚙️ Database Info

Already configured in `settings.py`:
```
Database: web_db
Host: localhost  
User: root
Password: root@2001
```

Make sure MySQL is running!

---

## 🎨 Pages Available

- 🏠 **Home** - Hero, stats, services, projects, testimonials
- 📖 **About** - Story, mission, team, values
- 🛠️ **Services** - All services with details
- 💼 **Projects** - Portfolio with filters
- 📧 **Contact** - Contact form + info

---

## 🔧 Common Commands

### Start Server
```bash
python manage.py runserver
```

### Create Admin User
```bash
python manage.py createsuperuser
```

### Apply Database Changes
```bash
python manage.py makemigrations
python manage.py migrate
```

### Collect Static Files
```bash
python manage.py collectstatic
```

---

## 💡 Quick Tips

- **Mobile Menu**: Click hamburger icon (3 lines)
- **Admin Panel**: Use to manage ALL content
- **Images**: Upload through admin = auto optimized
- **Colors**: Edit in `static/css/style.css`
- **Sample Data**: Already populated if you ran setup script

---

## 🆘 Troubleshooting

**Server won't start?**
```bash
# Make sure you're in the right directory
cd harrison_tech

# Activate virtual environment
source venv/bin/activate

# Try again
python manage.py runserver
```

**Database error?**
- Check MySQL is running
- Verify database `web_db` exists
- Run migrations: `python manage.py migrate`

**Static files missing?**
```bash
python manage.py collectstatic
```

---

## 📱 Test Your Website

1. ✅ Visit homepage
2. ✅ Click all menu items
3. ✅ Try mobile view (browser DevTools)
4. ✅ Submit contact form
5. ✅ Subscribe to newsletter
6. ✅ Login to admin panel

---

## 🎁 What's Included

✅ 5 Beautiful pages
✅ Fully responsive design
✅ Admin panel (manage everything)
✅ Contact form (working)
✅ Newsletter system
✅ Image uploads
✅ Sample data
✅ Modern animations
✅ Dark theme
✅ Premium UI/UX

---

## 📚 Learn More

1. **PROJECT_STRUCTURE.md** - Full overview
2. **README.md** - Detailed guide
3. **DEPLOYMENT_GUIDE.md** - Go live guide

---

## 🎉 Ready to Launch!

Your website is **production-ready**. Just:
1. Add your images
2. Customize content
3. Follow DEPLOYMENT_GUIDE.md to go live

---

**Need help?** Check the documentation files above! 📚

**Happy coding!** 🚀✨
