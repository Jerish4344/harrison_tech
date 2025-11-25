// HarrisoN Tech - Main JavaScript

// ============================================
// DOM Ready
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    initPreloader();
    initNavbar();
    initScrollToTop();
    initAnimations();
    initNewsletterForm();
    initAlerts();
});

// ============================================
// Preloader
// ============================================

function initPreloader() {
    const preloader = document.getElementById('preloader');
    
    window.addEventListener('load', () => {
        setTimeout(() => {
            preloader.classList.add('hidden');
        }, 1000);
    });
}

// ============================================
// Navbar
// ============================================

function initNavbar() {
    const navbar = document.getElementById('navbar');
    const hamburger = document.getElementById('hamburger');
    const navMenu = document.getElementById('navMenu');
    
    // Navbar scroll effect
    window.addEventListener('scroll', () => {
        if (window.scrollY > 100) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });
    
    // Mobile menu toggle
    if (hamburger && navMenu) {
        hamburger.addEventListener('click', () => {
            hamburger.classList.toggle('active');
            navMenu.classList.toggle('active');
        });
        
        // Close menu when clicking on links
        const navLinks = navMenu.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                hamburger.classList.remove('active');
                navMenu.classList.remove('active');
            });
        });
    }
}

// ============================================
// Scroll to Top
// ============================================

function initScrollToTop() {
    const scrollBtn = document.getElementById('scrollToTop');
    
    if (scrollBtn) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 500) {
                scrollBtn.classList.add('visible');
            } else {
                scrollBtn.classList.remove('visible');
            }
        });
        
        scrollBtn.addEventListener('click', () => {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }
}

// ============================================
// Animations (AOS)
// ============================================

function initAnimations() {
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 800,
            easing: 'ease-in-out',
            once: true,
            offset: 100,
            delay: 100
        });
    }
}

// ============================================
// Newsletter Form
// ============================================

function initNewsletterForm() {
    const form = document.getElementById('newsletterForm');
    const message = document.getElementById('newsletterMessage');
    
    if (form) {
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const email = form.querySelector('input[name="email"]').value;
            const csrfToken = form.querySelector('input[name="csrfmiddlewaretoken"]').value;
            
            try {
                const response = await fetch('/newsletter/subscribe/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/x-www-form-urlencoded',
                        'X-CSRFToken': csrfToken
                    },
                    body: `email=${encodeURIComponent(email)}`
                });
                
                const data = await response.json();
                
                if (data.success) {
                    showMessage(message, data.message, 'success');
                    form.reset();
                } else {
                    showMessage(message, data.message, 'error');
                }
            } catch (error) {
                showMessage(message, 'An error occurred. Please try again.', 'error');
            }
        });
    }
}

// ============================================
// Message Helper
// ============================================

function showMessage(element, text, type) {
    if (!element) return;
    
    element.textContent = text;
    element.className = `alert alert-${type}`;
    element.style.display = 'block';
    element.style.marginTop = '15px';
    element.style.padding = '12px';
    element.style.borderRadius = '8px';
    element.style.fontSize = '14px';
    
    setTimeout(() => {
        element.style.display = 'none';
    }, 5000);
}

// ============================================
// Alert Close Buttons
// ============================================

function initAlerts() {
    const closeButtons = document.querySelectorAll('.alert-close');
    
    closeButtons.forEach(button => {
        button.addEventListener('click', function() {
            this.parentElement.style.display = 'none';
        });
    });
    
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => {
                alert.style.display = 'none';
            }, 300);
        }, 5000);
    });
}

// ============================================
// Smooth Scroll for Anchor Links
// ============================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        if (href !== '#' && href !== '') {
            e.preventDefault();
            const target = document.querySelector(href);
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    });
});

// ============================================
// Parallax Effect for Hero Section
// ============================================

window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const hero = document.querySelector('.hero-content');
    
    if (hero) {
        hero.style.transform = `translateY(${scrolled * 0.3}px)`;
        hero.style.opacity = 1 - (scrolled * 0.002);
    }
});

// ============================================
// Counter Animation
// ============================================

function animateCounter(element, target, duration = 2000) {
    let start = 0;
    const increment = target / (duration / 16);
    
    const timer = setInterval(() => {
        start += increment;
        if (start >= target) {
            element.textContent = target;
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(start);
        }
    }, 16);
}

// Trigger counter animation when in viewport
const observerOptions = {
    threshold: 0.5,
    rootMargin: '0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting && !entry.target.classList.contains('animated')) {
            const numbers = entry.target.querySelectorAll('.stat-number');
            numbers.forEach(num => {
                const value = parseInt(num.textContent.replace(/[^0-9]/g, ''));
                if (!isNaN(value)) {
                    num.textContent = '0';
                    animateCounter(num, value);
                }
            });
            entry.target.classList.add('animated');
        }
    });
}, observerOptions);

const statsSection = document.querySelector('.hero-stats');
if (statsSection) {
    observer.observe(statsSection);
}

// ============================================
// Form Validation
// ============================================

function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Add validation to all forms
document.querySelectorAll('form').forEach(form => {
    const emailInputs = form.querySelectorAll('input[type="email"]');
    
    emailInputs.forEach(input => {
        input.addEventListener('blur', function() {
            if (this.value && !validateEmail(this.value)) {
                this.style.borderColor = '#f5576c';
                showValidationError(this, 'Please enter a valid email address');
            } else {
                this.style.borderColor = '';
                removeValidationError(this);
            }
        });
    });
});

function showValidationError(input, message) {
    removeValidationError(input);
    
    const error = document.createElement('div');
    error.className = 'validation-error';
    error.textContent = message;
    error.style.color = '#f5576c';
    error.style.fontSize = '12px';
    error.style.marginTop = '5px';
    
    input.parentNode.appendChild(error);
}

function removeValidationError(input) {
    const error = input.parentNode.querySelector('.validation-error');
    if (error) {
        error.remove();
    }
}

// ============================================
// Lazy Loading Images
// ============================================

if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.add('loaded');
                imageObserver.unobserve(img);
            }
        });
    });
    
    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// ============================================
// Cursor Effect (Optional Enhancement)
// ============================================

const cursor = {
    x: 0,
    y: 0,
    init() {
        document.addEventListener('mousemove', (e) => {
            this.x = e.clientX;
            this.y = e.clientY;
        });
    }
};

cursor.init();

console.log('%c🚀 HarrisoN Tech ', 'background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 10px 20px; font-size: 16px; font-weight: bold;');
console.log('%cWebsite loaded successfully!', 'color: #43e97b; font-size: 12px;');
