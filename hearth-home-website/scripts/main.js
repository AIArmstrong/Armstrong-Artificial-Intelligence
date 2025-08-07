/**
 * Hearth & Home - Main JavaScript File
 * Professional Real Estate Investment Website
 */

// Utility Functions
const utils = {
    // DOM Helper Functions
    $(selector) {
        return document.querySelector(selector);
    },
    
    $$(selector) {
        return document.querySelectorAll(selector);
    },
    
    // Debounce function for performance
    debounce(func, wait, immediate) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                timeout = null;
                if (!immediate) func(...args);
            };
            const callNow = immediate && !timeout;
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
            if (callNow) func(...args);
        };
    },
    
    // Throttle function for scroll events
    throttle(func, limit) {
        let inThrottle;
        return function() {
            const args = arguments;
            const context = this;
            if (!inThrottle) {
                func.apply(context, args);
                inThrottle = true;
                setTimeout(() => inThrottle = false, limit);
            }
        }
    },
    
    // Smooth scroll to element
    scrollTo(element, offset = 0) {
        const elementPosition = element.offsetTop - offset;
        window.scrollTo({
            top: elementPosition,
            behavior: 'smooth'
        });
    },
    
    // Add class with animation
    addClass(element, className) {
        element.classList.add(className);
    },
    
    // Remove class
    removeClass(element, className) {
        element.classList.remove(className);
    },
    
    // Toggle class
    toggleClass(element, className) {
        element.classList.toggle(className);
    },
    
    // Check if element is in viewport
    isInViewport(element) {
        const rect = element.getBoundingClientRect();
        return (
            rect.top >= 0 &&
            rect.left >= 0 &&
            rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
            rect.right <= (window.innerWidth || document.documentElement.clientWidth)
        );
    },
    
    // Format phone number
    formatPhone(phone) {
        const cleaned = phone.replace(/\D/g, '');
        const match = cleaned.match(/^(\d{3})(\d{3})(\d{4})$/);
        if (match) {
            return `(${match[1]}) ${match[2]}-${match[3]}`;
        }
        return phone;
    },
    
    // Validate email
    validateEmail(email) {
        const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return re.test(email);
    },
    
    // Show loading state
    showLoading(button) {
        const originalText = button.innerHTML;
        button.innerHTML = '<span class="spinner"></span> Processing...';
        button.disabled = true;
        return originalText;
    },
    
    // Hide loading state
    hideLoading(button, originalText) {
        button.innerHTML = originalText;
        button.disabled = false;
    }
};

// Parallax Effect Handler
const ParallaxHandler = {
    init() {
        this.elements = [];
        this.setupParallax();
        this.bindEvents();
    },
    
    setupParallax() {
        // Add data-parallax attributes to elements in HTML for this to work
        const parallaxElements = document.querySelectorAll('[data-parallax]');
        parallaxElements.forEach(element => {
            const speed = element.dataset.parallax || 0.5;
            this.elements.push({ element, speed: parseFloat(speed) });
        });
    },
    
    bindEvents() {
        let ticking = false;
        const updateParallax = () => {
            const scrolled = window.pageYOffset;
            
            this.elements.forEach(({ element, speed }) => {
                const yPos = -(scrolled * speed);
                element.style.transform = `translate3d(0, ${yPos}px, 0)`;
            });
            
            ticking = false;
        };
        
        window.addEventListener('scroll', () => {
            if (!ticking) {
                requestAnimationFrame(updateParallax);
                ticking = true;
            }
        });
    }
};

// Smooth Reveal Animation Observer
const RevealAnimations = {
    init() {
        this.observeElements();
        this.addStaggeredAnimations();
    },
    
    observeElements() {
        const options = {
            threshold: 0.1,
            rootMargin: '0px 0px -100px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry, index) => {
                if (entry.isIntersecting) {
                    setTimeout(() => {
                        entry.target.classList.add('revealed');
                        
                        // Add ripple effect for cards
                        if (entry.target.classList.contains('situation-card') || 
                            entry.target.classList.contains('testimonial-card')) {
                            this.addRippleEffect(entry.target);
                        }
                    }, index * 100);
                    observer.unobserve(entry.target);
                }
            });
        }, options);
        
        // Observe multiple element types
        const elementsToReveal = document.querySelectorAll(
            '.situation-card, .testimonial-card, .step, .trust-stat, .value, .form-card'
        );
        
        elementsToReveal.forEach(element => {
            element.style.opacity = '0';
            element.style.transform = 'translateY(30px)';
            element.style.transition = 'all 0.8s cubic-bezier(0.23, 1, 0.32, 1)';
            observer.observe(element);
        });
    },
    
    addStaggeredAnimations() {
        const groups = document.querySelectorAll('.situations-grid, .testimonials-grid, .steps-container');
        
        groups.forEach(group => {
            const children = group.children;
            Array.from(children).forEach((child, index) => {
                child.style.transitionDelay = `${index * 0.1}s`;
            });
        });
    },
    
    addRippleEffect(element) {
        const ripple = document.createElement('span');
        ripple.className = 'ripple-effect';
        element.appendChild(ripple);
        
        setTimeout(() => {
            ripple.remove();
        }, 1000);
    }
};

// Navigation Handler with Enhanced Smooth Scrolling
const NavigationHandler = {
    init() {
        this.bindEvents();
        this.setActiveNav();
        this.handleStickyHeader();
        this.addMagneticEffect();
    },
    
    bindEvents() {
        // Mobile menu toggle with smooth animation
        const navToggle = utils.$('#nav-toggle');
        const navMenu = utils.$('#nav-menu');
        
        if (navToggle && navMenu) {
            navToggle.addEventListener('click', () => {
                const isActive = navMenu.classList.contains('active');
                
                if (!isActive) {
                    navMenu.style.display = 'flex';
                    setTimeout(() => {
                        utils.addClass(navMenu, 'active');
                        utils.addClass(navToggle, 'active');
                    }, 10);
                } else {
                    utils.removeClass(navMenu, 'active');
                    utils.removeClass(navToggle, 'active');
                    setTimeout(() => {
                        navMenu.style.display = '';
                    }, 300);
                }
            });
        }
        
        // Enhanced smooth scroll with easing
        const navLinks = utils.$$('.nav-link, .btn[href^="#"]');
        navLinks.forEach(link => {
            link.addEventListener('click', (e) => {
                const href = link.getAttribute('href');
                if (href && href.startsWith('#')) {
                    e.preventDefault();
                    const target = utils.$(href);
                    if (target) {
                        this.smoothScrollTo(target, 80);
                        
                        // Close mobile menu if open
                        if (navMenu) {
                            utils.removeClass(navMenu, 'active');
                            utils.removeClass(navToggle, 'active');
                        }
                    }
                }
            });
        });
        
        // Close mobile menu when clicking outside
        document.addEventListener('click', (e) => {
            if (navMenu && navToggle && 
                !navMenu.contains(e.target) && 
                !navToggle.contains(e.target) &&
                navMenu.classList.contains('active')) {
                utils.removeClass(navMenu, 'active');
                utils.removeClass(navToggle, 'active');
            }
        });
    },
    
    setActiveNav() {
        const sections = utils.$$('section[id]');
        const navLinks = utils.$$('.nav-link');
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const targetId = entry.target.id;
                    
                    // Remove active class from all nav links
                    navLinks.forEach(link => {
                        utils.removeClass(link, 'active');
                    });
                    
                    // Add active class to corresponding nav link
                    const activeLink = utils.$(`.nav-link[href="#${targetId}"]`);
                    if (activeLink) {
                        utils.addClass(activeLink, 'active');
                    }
                }
            });
        }, {
            threshold: 0.3,
            rootMargin: '-80px 0px -50% 0px'
        });
        
        sections.forEach(section => {
            observer.observe(section);
        });
    },
    
    handleStickyHeader() {
        const header = utils.$('.header');
        if (!header) return;
        
        let lastScrollY = 0;
        let ticking = false;
        
        const updateHeader = () => {
            const scrollY = window.scrollY;
            
            if (scrollY > 100) {
                utils.addClass(header, 'scrolled');
                
                // Hide/show on scroll direction
                if (scrollY > lastScrollY && scrollY > 500) {
                    header.style.transform = 'translateY(-100%)';
                } else {
                    header.style.transform = 'translateY(0)';
                }
            } else {
                utils.removeClass(header, 'scrolled');
                header.style.transform = 'translateY(0)';
            }
            
            lastScrollY = scrollY;
            ticking = false;
        };
        
        window.addEventListener('scroll', () => {
            if (!ticking) {
                requestAnimationFrame(updateHeader);
                ticking = true;
            }
        });
    },
    
    smoothScrollTo(target, offset = 0) {
        const startPosition = window.pageYOffset;
        const targetPosition = target.getBoundingClientRect().top + startPosition - offset;
        const distance = targetPosition - startPosition;
        const duration = 1000;
        let start = null;
        
        const easeInOutCubic = (t) => {
            return t < 0.5 
                ? 4 * t * t * t 
                : (t - 1) * (2 * t - 2) * (2 * t - 2) + 1;
        };
        
        const animation = (currentTime) => {
            if (start === null) start = currentTime;
            const timeElapsed = currentTime - start;
            const progress = Math.min(timeElapsed / duration, 1);
            const ease = easeInOutCubic(progress);
            
            window.scrollTo(0, startPosition + distance * ease);
            
            if (timeElapsed < duration) {
                requestAnimationFrame(animation);
            }
        };
        
        requestAnimationFrame(animation);
    },
    
    addMagneticEffect() {
        const magneticElements = utils.$$('.btn, .nav-link');
        
        magneticElements.forEach(element => {
            element.addEventListener('mousemove', (e) => {
                const rect = element.getBoundingClientRect();
                const x = e.clientX - rect.left - rect.width / 2;
                const y = e.clientY - rect.top - rect.height / 2;
                
                element.style.transform = `translate(${x * 0.15}px, ${y * 0.15}px)`;
            });
            
            element.addEventListener('mouseleave', () => {
                element.style.transform = '';
            });
        });
    }
};

// Form Handler
const FormHandler = {
    init() {
        this.bindEvents();
    },
    
    bindEvents() {
        // Cash offer form
        const cashOfferForm = utils.$('#cash-offer-form');
        if (cashOfferForm) {
            cashOfferForm.addEventListener('submit', (e) => {
                e.preventDefault();
                this.handleCashOfferSubmit(cashOfferForm);
            });
            
            // Real-time validation
            const inputs = cashOfferForm.querySelectorAll('input, select, textarea');
            inputs.forEach(input => {
                input.addEventListener('blur', () => {
                    this.validateField(input);
                });
                
                input.addEventListener('input', () => {
                    this.clearFieldError(input);
                    
                    // Format phone number on input
                    if (input.type === 'tel') {
                        input.value = utils.formatPhone(input.value);
                    }
                });
            });
        }
        
        // Contact form
        const contactForm = utils.$('#contact-form');
        if (contactForm) {
            contactForm.addEventListener('submit', (e) => {
                e.preventDefault();
                this.handleContactSubmit(contactForm);
            });
            
            // Real-time validation for contact form
            const contactInputs = contactForm.querySelectorAll('input, select, textarea');
            contactInputs.forEach(input => {
                input.addEventListener('blur', () => {
                    this.validateField(input);
                });
                
                input.addEventListener('input', () => {
                    this.clearFieldError(input);
                });
            });
        }
    },
    
    validateField(field) {
        const value = field.value.trim();
        const fieldType = field.type;
        const fieldName = field.name;
        let isValid = true;
        let errorMessage = '';
        
        // Required field validation
        if (field.hasAttribute('required') && !value) {
            isValid = false;
            errorMessage = 'This field is required';
        }
        
        // Email validation
        else if (fieldType === 'email' && value && !utils.validateEmail(value)) {
            isValid = false;
            errorMessage = 'Please enter a valid email address';
        }
        
        // Phone validation
        else if (fieldType === 'tel' && value) {
            const phoneRegex = /^\(\d{3}\)\s\d{3}-\d{4}$/;
            if (!phoneRegex.test(value)) {
                isValid = false;
                errorMessage = 'Please enter a valid phone number';
            }
        }
        
        // Address validation (basic)
        else if (fieldName === 'address' && value) {
            if (value.length < 10) {
                isValid = false;
                errorMessage = 'Please enter a complete address';
            }
        }
        
        // Name validation
        else if (fieldName === 'name' && value) {
            if (value.length < 2) {
                isValid = false;
                errorMessage = 'Please enter a valid name';
            }
        }
        
        this.showFieldValidation(field, isValid, errorMessage);
        return isValid;
    },
    
    showFieldValidation(field, isValid, errorMessage) {
        const formGroup = field.closest('.form-group');
        const existingError = formGroup.querySelector('.error-message');
        
        // Remove existing error message
        if (existingError) {
            existingError.remove();
        }
        
        // Remove validation classes
        utils.removeClass(formGroup, 'has-error');
        utils.removeClass(formGroup, 'has-success');
        
        if (!isValid) {
            // Add error state
            utils.addClass(formGroup, 'has-error');
            
            // Add error message
            const errorElement = document.createElement('span');
            errorElement.className = 'error-message';
            errorElement.textContent = errorMessage;
            formGroup.appendChild(errorElement);
        } else if (field.value.trim()) {
            // Add success state for filled fields
            utils.addClass(formGroup, 'has-success');
        }
    },
    
    clearFieldError(field) {
        const formGroup = field.closest('.form-group');
        const errorMessage = formGroup.querySelector('.error-message');
        
        if (errorMessage) {
            errorMessage.remove();
        }
        
        utils.removeClass(formGroup, 'has-error');
    },
    
    validateForm(form) {
        const fields = form.querySelectorAll('input[required], select[required], textarea[required]');
        let isValid = true;
        
        fields.forEach(field => {
            if (!this.validateField(field)) {
                isValid = false;
            }
        });
        
        return isValid;
    },
    
    async handleCashOfferSubmit(form) {
        // Validate form
        if (!this.validateForm(form)) {
            this.showFormMessage(form, 'Please correct the errors above.', 'error');
            return;
        }
        
        // Get form data
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());
        
        // Show loading state
        const submitButton = form.querySelector('button[type="submit"]');
        const originalText = utils.showLoading(submitButton);
        
        try {
            // Simulate API call (replace with actual endpoint)
            await this.submitFormData('/api/cash-offer', data);
            
            // Success handling
            this.showFormMessage(form, 'Thank you! We\'ll contact you within 24 hours with your cash offer.', 'success');
            form.reset();
            
            // Track conversion (replace with actual analytics)
            this.trackConversion('cash_offer_submitted', data);
            
        } catch (error) {
            console.error('Form submission error:', error);
            this.showFormMessage(form, 'Sorry, there was an error submitting your request. Please try again or call us directly.', 'error');
        } finally {
            utils.hideLoading(submitButton, originalText);
        }
    },
    
    async handleContactSubmit(form) {
        // Validate form
        if (!this.validateForm(form)) {
            this.showFormMessage(form, 'Please correct the errors above.', 'error');
            return;
        }
        
        // Get form data
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());
        
        // Show loading state
        const submitButton = form.querySelector('button[type="submit"]');
        const originalText = utils.showLoading(submitButton);
        
        try {
            // Simulate API call (replace with actual endpoint)
            await this.submitFormData('/api/contact', data);
            
            // Success handling
            this.showFormMessage(form, 'Thank you for your message! We\'ll get back to you within 24 hours.', 'success');
            form.reset();
            
            // Track conversion
            this.trackConversion('contact_form_submitted', data);
            
        } catch (error) {
            console.error('Form submission error:', error);
            this.showFormMessage(form, 'Sorry, there was an error sending your message. Please try again or call us directly.', 'error');
        } finally {
            utils.hideLoading(submitButton, originalText);
        }
    },
    
    async submitFormData(endpoint, data) {
        // Simulate API call with delay
        return new Promise((resolve, reject) => {
            setTimeout(() => {
                // In production, replace this with actual fetch call
                /*
                fetch(endpoint, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(data)
                })
                .then(response => response.json())
                .then(resolve)
                .catch(reject);
                */
                
                // Simulate success for demo
                resolve({ success: true, message: 'Form submitted successfully' });
            }, 2000);
        });
    },
    
    showFormMessage(form, message, type) {
        // Remove existing messages
        const existingMessage = form.querySelector('.form-message');
        if (existingMessage) {
            existingMessage.remove();
        }
        
        // Create message element
        const messageElement = document.createElement('div');
        messageElement.className = `form-message alert alert-${type}`;
        messageElement.innerHTML = `
            <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-triangle'}"></i>
            ${message}
        `;
        
        // Insert at top of form
        form.insertBefore(messageElement, form.firstChild);
        
        // Scroll to message
        messageElement.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        
        // Auto-remove success messages after 5 seconds
        if (type === 'success') {
            setTimeout(() => {
                if (messageElement.parentNode) {
                    messageElement.remove();
                }
            }, 5000);
        }
    },
    
    trackConversion(event, data) {
        // Google Analytics 4 tracking (replace with your GA4 measurement ID)
        if (typeof gtag !== 'undefined') {
            gtag('event', event, {
                'event_category': 'Form Submission',
                'event_label': data.propertyType || data.subject || 'Unknown',
                'value': 1
            });
        }
        
        // Facebook Pixel tracking (if installed)
        if (typeof fbq !== 'undefined') {
            fbq('track', 'Lead', {
                content_name: event,
                value: 1,
                currency: 'USD'
            });
        }
        
        // Console log for debugging
        console.log('Conversion tracked:', event, data);
    }
};

// FAQ Handler
const FAQHandler = {
    init() {
        this.bindEvents();
    },
    
    bindEvents() {
        const faqQuestions = utils.$$('.faq-question');
        
        faqQuestions.forEach(question => {
            question.addEventListener('click', () => {
                const faqItem = question.closest('.faq-item');
                const isActive = faqItem.classList.contains('active');
                
                // Close all other FAQ items
                utils.$$('.faq-item').forEach(item => {
                    utils.removeClass(item, 'active');
                });
                
                // Toggle current item
                if (!isActive) {
                    utils.addClass(faqItem, 'active');
                }
            });
        });
    }
};

// Enhanced Animation Handler
const AnimationHandler = {
    init() {
        this.observeElements();
        this.initCounterAnimation();
        this.addHoverEffects();
        this.initTypewriter();
    },
    
    observeElements() {
        const animatedElements = utils.$$('[data-animate]');
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const element = entry.target;
                    const animationType = element.dataset.animate;
                    
                    utils.addClass(element, `animate-${animationType}`);
                    observer.unobserve(element);
                }
            });
        }, {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        });
        
        animatedElements.forEach(element => {
            observer.observe(element);
        });
    },
    
    initCounterAnimation() {
        const counters = utils.$$('.stat-number');
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    this.animateCounter(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.5
        });
        
        counters.forEach(counter => {
            observer.observe(counter);
        });
    },
    
    animateCounter(element) {
        const target = element.textContent;
        const isNumber = /^\d+/.test(target);
        
        if (!isNumber) return;
        
        const finalNumber = parseInt(target.replace(/\D/g, ''));
        const suffix = target.replace(/^\d+/, '');
        const duration = 2500;
        let start = null;
        
        const easeOutQuart = (t) => 1 - Math.pow(1 - t, 4);
        
        const animation = (currentTime) => {
            if (start === null) start = currentTime;
            const timeElapsed = currentTime - start;
            const progress = Math.min(timeElapsed / duration, 1);
            const ease = easeOutQuart(progress);
            const current = Math.floor(finalNumber * ease);
            
            element.textContent = current.toLocaleString() + suffix;
            
            if (timeElapsed < duration) {
                requestAnimationFrame(animation);
            } else {
                element.textContent = finalNumber.toLocaleString() + suffix;
            }
        };
        
        requestAnimationFrame(animation);
    },
    
    addHoverEffects() {
        // Add tilt effect to cards
        const cards = utils.$$('.situation-card, .testimonial-card, .form-card');
        
        cards.forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                
                const rotateX = (y - centerY) / 10;
                const rotateY = (centerX - x) / 10;
                
                card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateZ(10px)`;
            });
            
            card.addEventListener('mouseleave', () => {
                card.style.transform = '';
            });
        });
    },
    
    initTypewriter() {
        const typewriterElements = utils.$$('[data-typewriter]');
        
        typewriterElements.forEach(element => {
            const text = element.textContent;
            const speed = element.dataset.typewriterSpeed || 50;
            element.textContent = '';
            let index = 0;
            
            const type = () => {
                if (index < text.length) {
                    element.textContent += text.charAt(index);
                    index++;
                    setTimeout(type, speed);
                }
            };
            
            // Start typewriter when element is in view
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        type();
                        observer.unobserve(entry.target);
                    }
                });
            });
            
            observer.observe(element);
        });
    }
};

// Utility Features
const UtilityFeatures = {
    init() {
        this.handlePhoneLinks();
        this.handleExternalLinks();
        this.addScrollToTopButton();
        this.handleKeyboardNavigation();
    },
    
    handlePhoneLinks() {
        // Update phone links to work properly
        const phoneLinks = utils.$$('a[href^="tel:"]');
        phoneLinks.forEach(link => {
            link.addEventListener('click', () => {
                // Track phone call clicks
                this.trackEvent('phone_call_clicked', {
                    'event_category': 'Contact',
                    'event_label': 'Phone Call',
                    'value': 1
                });
            });
        });
    },
    
    handleExternalLinks() {
        const externalLinks = utils.$$('a[href^="http"]');
        externalLinks.forEach(link => {
            if (!link.hostname.includes(window.location.hostname)) {
                link.setAttribute('target', '_blank');
                link.setAttribute('rel', 'noopener noreferrer');
            }
        });
    },
    
    addScrollToTopButton() {
        // Create scroll to top button
        const scrollButton = document.createElement('button');
        scrollButton.className = 'scroll-to-top';
        scrollButton.innerHTML = '<i class="fas fa-chevron-up"></i>';
        scrollButton.setAttribute('aria-label', 'Scroll to top');
        document.body.appendChild(scrollButton);
        
        // Show/hide based on scroll position
        const handleScroll = utils.throttle(() => {
            if (window.scrollY > 500) {
                utils.addClass(scrollButton, 'visible');
            } else {
                utils.removeClass(scrollButton, 'visible');
            }
        }, 10);
        
        window.addEventListener('scroll', handleScroll);
        
        // Handle click
        scrollButton.addEventListener('click', () => {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    },
    
    handleKeyboardNavigation() {
        // Handle Enter key on clickable elements
        const clickableElements = utils.$$('[role="button"], .faq-question');
        
        clickableElements.forEach(element => {
            element.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    element.click();
                }
            });
        });
    },
    
    trackEvent(eventName, parameters) {
        // Google Analytics 4 event tracking
        if (typeof gtag !== 'undefined') {
            gtag('event', eventName, parameters);
        }
        
        console.log('Event tracked:', eventName, parameters);
    }
};

// Performance Monitoring
const PerformanceMonitor = {
    init() {
        this.monitorPageLoad();
        this.monitorCoreWebVitals();
    },
    
    monitorPageLoad() {
        window.addEventListener('load', () => {
            const loadTime = performance.now();
            console.log(`Page loaded in ${loadTime.toFixed(2)}ms`);
            
            // Track page load time
            if (typeof gtag !== 'undefined') {
                gtag('event', 'page_load_time', {
                    'event_category': 'Performance',
                    'value': Math.round(loadTime)
                });
            }
        });
    },
    
    monitorCoreWebVitals() {
        // Monitor Core Web Vitals (requires web-vitals library)
        if (typeof webVitals !== 'undefined') {
            webVitals.getCLS(this.sendToAnalytics);
            webVitals.getFID(this.sendToAnalytics);
            webVitals.getFCP(this.sendToAnalytics);
            webVitals.getLCP(this.sendToAnalytics);
            webVitals.getTTFB(this.sendToAnalytics);
        }
    },
    
    sendToAnalytics(metric) {
        if (typeof gtag !== 'undefined') {
            gtag('event', metric.name, {
                'event_category': 'Web Vitals',
                'value': Math.round(metric.value),
                'metric_id': metric.id,
                'metric_value': metric.value,
                'metric_delta': metric.delta
            });
        }
        
        console.log('Core Web Vital:', metric);
    }
};

// Error Handling
const ErrorHandler = {
    init() {
        this.handleGlobalErrors();
        this.handlePromiseRejections();
    },
    
    handleGlobalErrors() {
        window.addEventListener('error', (e) => {
            console.error('Global error:', e.error);
            
            // Track error in analytics
            if (typeof gtag !== 'undefined') {
                gtag('event', 'javascript_error', {
                    'event_category': 'Error',
                    'event_label': e.error.message,
                    'value': 1
                });
            }
        });
    },
    
    handlePromiseRejections() {
        window.addEventListener('unhandledrejection', (e) => {
            console.error('Unhandled promise rejection:', e.reason);
            
            // Track promise rejection in analytics
            if (typeof gtag !== 'undefined') {
                gtag('event', 'promise_rejection', {
                    'event_category': 'Error',
                    'event_label': e.reason.toString(),
                    'value': 1
                });
            }
        });
    }
};

// Main Application
const HearthHomeApp = {
    init() {
        // Wait for DOM to be ready
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', () => {
                this.start();
            });
        } else {
            this.start();
        }
    },
    
    start() {
        console.log('🔥 Hearth & Home Premium Experience Starting...');
        
        try {
            // Initialize all components with enhanced features
            ParallaxHandler.init();
            RevealAnimations.init();
            NavigationHandler.init();
            FormHandler.init();
            FAQHandler.init();
            AnimationHandler.init();
            UtilityFeatures.init();
            PerformanceMonitor.init();
            ErrorHandler.init();
            
            // Add premium loading animation
            this.addLoadingAnimation();
            
            // Add some CSS for components not defined in CSS
            this.injectAdditionalStyles();
            
            // Initialize smooth page transitions
            this.initPageTransitions();
            
            console.log('✅ Hearth & Home Premium Experience Ready!');
            
        } catch (error) {
            console.error('❌ Error starting Hearth & Home App:', error);
        }
    },
    
    addLoadingAnimation() {
        // Create premium loading overlay
        const loader = document.createElement('div');
        loader.className = 'page-loader';
        loader.innerHTML = `
            <div class="loader-content">
                <div class="loader-logo">
                    <i class="fas fa-home"></i>
                </div>
                <div class="loader-text">Hearth & Home</div>
                <div class="loader-progress">
                    <div class="loader-progress-bar"></div>
                </div>
            </div>
        `;
        document.body.appendChild(loader);
        
        // Animate progress bar
        const progressBar = loader.querySelector('.loader-progress-bar');
        let progress = 0;
        
        const animateProgress = () => {
            progress += Math.random() * 30;
            if (progress > 90) progress = 90;
            progressBar.style.width = progress + '%';
            
            if (progress < 90) {
                setTimeout(animateProgress, 200);
            }
        };
        
        animateProgress();
        
        // Remove loader when page is fully loaded
        window.addEventListener('load', () => {
            progressBar.style.width = '100%';
            setTimeout(() => {
                loader.style.opacity = '0';
                loader.style.pointerEvents = 'none';
                setTimeout(() => {
                    loader.remove();
                    // Trigger entrance animations
                    document.body.classList.add('loaded');
                }, 500);
            }, 500);
        });
    },
    
    initPageTransitions() {
        // Add smooth transitions between sections
        const sections = document.querySelectorAll('section');
        
        sections.forEach(section => {
            section.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        });
        
        // Add entrance animations for hero elements
        const heroElements = document.querySelectorAll('.hero-title, .hero-subtitle, .hero-benefits');
        heroElements.forEach((element, index) => {
            element.style.opacity = '0';
            element.style.transform = 'translateY(30px)';
            setTimeout(() => {
                element.style.transition = 'all 0.8s cubic-bezier(0.23, 1, 0.32, 1)';
                element.style.opacity = '1';
                element.style.transform = 'translateY(0)';
            }, 500 + (index * 200));
        });
    },
    
    injectAdditionalStyles() {
        const style = document.createElement('style');
        style.textContent = `
            /* Smooth reveal animation */
            .revealed {
                opacity: 1 !important;
                transform: translateY(0) !important;
            }
            
            /* Ripple effect */
            .ripple-effect {
                position: absolute;
                width: 100px;
                height: 100px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(210, 105, 30, 0.3) 0%, transparent 70%);
                transform: translate(-50%, -50%) scale(0);
                animation: ripple 1s ease-out;
                pointer-events: none;
                top: 50%;
                left: 50%;
            }
            
            @keyframes ripple {
                to {
                    transform: translate(-50%, -50%) scale(4);
                    opacity: 0;
                }
            }
            
            /* Mobile menu animation */
            .nav-menu {
                transition: all 0.4s cubic-bezier(0.23, 1, 0.32, 1);
            }
            
            .nav-menu.active {
                transform: translateX(0) !important;
                opacity: 1 !important;
            }
            
            /* Header smooth transition */
            .header {
                transition: all 0.4s cubic-bezier(0.23, 1, 0.32, 1);
            }
            
            /* Magnetic button effect */
            .btn, .nav-link {
                transition: transform 0.2s cubic-bezier(0.23, 1, 0.32, 1);
            }
            
            /* Card 3D effect */
            .situation-card, .testimonial-card, .form-card {
                transition: transform 0.3s cubic-bezier(0.23, 1, 0.32, 1);
                transform-style: preserve-3d;
            }
            
            /* Page Loader Styles */
            .page-loader {
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: linear-gradient(135deg, #FFF8DC 0%, #F5F5DC 50%, #FAF6F0 100%);
                z-index: 9999;
                display: flex;
                align-items: center;
                justify-content: center;
                transition: opacity 0.5s ease;
            }
            
            .loader-content {
                text-align: center;
            }
            
            .loader-logo {
                font-size: 4rem;
                color: #D2691E;
                animation: pulse 1.5s ease-in-out infinite;
                margin-bottom: 1rem;
            }
            
            @keyframes pulse {
                0%, 100% { transform: scale(1); opacity: 1; }
                50% { transform: scale(1.1); opacity: 0.8; }
            }
            
            .loader-text {
                font-family: 'Playfair Display', serif;
                font-size: 2rem;
                color: #8B4513;
                margin-bottom: 2rem;
                font-weight: 600;
            }
            
            .loader-progress {
                width: 200px;
                height: 4px;
                background: rgba(139, 69, 19, 0.1);
                border-radius: 2px;
                overflow: hidden;
                margin: 0 auto;
            }
            
            .loader-progress-bar {
                height: 100%;
                background: linear-gradient(90deg, #D2691E 0%, #FF6347 50%, #DAA520 100%);
                border-radius: 2px;
                width: 0;
                transition: width 0.3s ease;
                box-shadow: 0 0 10px rgba(210, 105, 30, 0.5);
            }
            
            /* Form Messages */
            .form-message {
                padding: 1rem;
                margin-bottom: 1rem;
                border-radius: 0.5rem;
                display: flex;
                align-items: center;
                gap: 0.5rem;
                font-weight: 500;
            }
            
            .alert-success {
                background-color: #d4edda;
                color: #155724;
                border: 1px solid #c3e6cb;
            }
            
            .alert-error {
                background-color: #f8d7da;
                color: #721c24;
                border: 1px solid #f5c6cb;
            }
            
            /* Scroll to Top Button */
            .scroll-to-top {
                position: fixed;
                bottom: 2rem;
                right: 2rem;
                width: 50px;
                height: 50px;
                background-color: var(--primary-color);
                color: white;
                border: none;
                border-radius: 50%;
                cursor: pointer;
                opacity: 0;
                visibility: hidden;
                transition: all 0.3s ease;
                z-index: 1000;
                display: flex;
                align-items: center;
                justify-content: center;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            }
            
            .scroll-to-top.visible {
                opacity: 1;
                visibility: visible;
            }
            
            .scroll-to-top:hover {
                background-color: var(--accent-color);
                transform: translateY(-2px);
                box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
            }
            
            /* Animation Classes */
            .animate-fadeInUp {
                animation: fadeInUp 0.6s ease-out forwards;
            }
            
            /* Header Scrolled State */
            .header.scrolled {
                background-color: rgba(255, 255, 255, 0.98);
                box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            }
            
            /* Mobile Menu Active State */
            .nav-toggle.active {
                color: var(--primary-color);
            }
            
            @media (max-width: 768px) {
                .scroll-to-top {
                    bottom: 1rem;
                    right: 1rem;
                    width: 45px;
                    height: 45px;
                }
            }
        `;
        document.head.appendChild(style);
    }
};

// Start the application
HearthHomeApp.init();