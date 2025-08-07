/**
 * Hearth & Home - Hyper-Modern Animation System
 * Advanced transitions and smooth interactions
 */

// Advanced Animation Utilities
const ModernAnimations = {
    // Custom easing functions for ultra-smooth animations
    easing: {
        smooth: 'cubic-bezier(0.25, 0.46, 0.45, 0.94)',
        bounce: 'cubic-bezier(0.68, -0.55, 0.265, 1.55)',
        gentle: 'cubic-bezier(0.23, 1, 0.32, 1)',
        swift: 'cubic-bezier(0.4, 0, 0.2, 1)',
        elegant: 'cubic-bezier(0.25, 0.46, 0.45, 0.94)'
    },

    // Initialize all modern animations
    init() {
        this.initParallax();
        this.initRevealAnimations();
        this.initGlassMorphism();
        this.init3DCards();
        this.initMagneticButtons();
        this.initSmoothScroll();
        this.initLoadingAnimation();
        this.initCounterAnimations();
        console.log('🔥 Modern animations initialized');
    },

    // Parallax scrolling system
    initParallax() {
        const parallaxElements = document.querySelectorAll('[data-parallax]');
        
        if (parallaxElements.length === 0) return;

        const handleParallax = () => {
            requestAnimationFrame(() => {
                const scrollTop = window.pageYOffset;
                
                parallaxElements.forEach(element => {
                    const speed = parseFloat(element.dataset.parallax) || 0.5;
                    const yPos = -(scrollTop * speed);
                    element.style.transform = `translateY(${yPos}px)`;
                });
            });
        };

        window.addEventListener('scroll', utils.throttle(handleParallax, 16));
    },

    // Staggered reveal animations on scroll
    initRevealAnimations() {
        const observerOptions = {
            threshold: 0.15,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const element = entry.target;
                    const delay = element.dataset.delay || 0;
                    
                    setTimeout(() => {
                        element.classList.add('animate-reveal');
                        
                        // Stagger child elements if they exist
                        const children = element.querySelectorAll('.stagger-item');
                        children.forEach((child, index) => {
                            setTimeout(() => {
                                child.classList.add('animate-reveal');
                            }, index * 100);
                        });
                    }, delay);
                    
                    observer.unobserve(element);
                }
            });
        }, observerOptions);

        // Observe elements with reveal animation
        const revealElements = document.querySelectorAll('[data-reveal]');
        revealElements.forEach(element => {
            element.classList.add('reveal-hidden');
            observer.observe(element);
        });
    },

    // Glass morphism effects
    initGlassMorphism() {
        const glassElements = document.querySelectorAll('.glass');
        
        glassElements.forEach(element => {
            // Add subtle movement on hover
            element.addEventListener('mouseenter', () => {
                element.style.transform = 'translateY(-2px)';
                element.style.boxShadow = '0 12px 40px rgba(139, 69, 19, 0.2)';
            });
            
            element.addEventListener('mouseleave', () => {
                element.style.transform = 'translateY(0)';
                element.style.boxShadow = '0 8px 32px rgba(139, 69, 19, 0.1)';
            });
        });
    },

    // 3D card tilt effects
    init3DCards() {
        const cards = document.querySelectorAll('.card-3d');
        
        cards.forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                
                const rotateX = (y - centerY) / 10;
                const rotateY = (centerX - x) / 10;
                
                card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale3d(1.02, 1.02, 1.02)`;
            });
            
            card.addEventListener('mouseleave', () => {
                card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)';
            });
        });
    },

    // Magnetic button effects
    initMagneticButtons() {
        const magneticButtons = document.querySelectorAll('.btn-magnetic');
        
        magneticButtons.forEach(button => {
            const strength = 20; // Magnetic pull strength
            
            button.addEventListener('mousemove', (e) => {
                const rect = button.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                
                const deltaX = (x - centerX) / centerX;
                const deltaY = (y - centerY) / centerY;
                
                const moveX = deltaX * strength;
                const moveY = deltaY * strength;
                
                button.style.transform = `translate(${moveX}px, ${moveY}px)`;
            });
            
            button.addEventListener('mouseleave', () => {
                button.style.transform = 'translate(0px, 0px)';
            });
        });
    },

    // Enhanced smooth scrolling
    initSmoothScroll() {
        // Override default scroll behavior
        const links = document.querySelectorAll('a[href^="#"]');
        
        links.forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const targetId = link.getAttribute('href').substring(1);
                const target = document.getElementById(targetId);
                
                if (target) {
                    this.smoothScrollTo(target);
                }
            });
        });
    },

    // Custom smooth scroll with easing
    smoothScrollTo(target, duration = 1000) {
        const targetPosition = target.offsetTop - 80;
        const startPosition = window.pageYOffset;
        const distance = targetPosition - startPosition;
        let startTime = null;

        const ease = (t) => {
            return t < 0.5 ? 4 * t * t * t : (t - 1) * (2 * t - 2) * (2 * t - 2) + 1;
        };

        const animation = (currentTime) => {
            if (startTime === null) startTime = currentTime;
            const timeElapsed = currentTime - startTime;
            const progress = Math.min(timeElapsed / duration, 1);
            
            window.scrollTo(0, startPosition + distance * ease(progress));
            
            if (timeElapsed < duration) {
                requestAnimationFrame(animation);
            }
        };

        requestAnimationFrame(animation);
    },

    // Loading animation with progress
    initLoadingAnimation() {
        const loader = document.createElement('div');
        loader.className = 'modern-loader';
        loader.innerHTML = `
            <div class="loader-content">
                <div class="fire-spinner">
                    <div class="spinner-ring"></div>
                    <div class="spinner-ring"></div>
                    <div class="spinner-center">🔥</div>
                </div>
                <div class="loader-text">Welcome to Hearth & Home</div>
                <div class="loader-progress">
                    <div class="progress-bar"></div>
                </div>
            </div>
        `;
        
        document.body.appendChild(loader);
        
        // Simulate loading progress
        let progress = 0;
        const progressBar = loader.querySelector('.progress-bar');
        
        const updateProgress = () => {
            progress += Math.random() * 20;
            if (progress > 100) progress = 100;
            
            progressBar.style.width = `${progress}%`;
            
            if (progress < 100) {
                setTimeout(updateProgress, 50 + Math.random() * 100);
            } else {
                setTimeout(() => {
                    loader.classList.add('fade-out');
                    setTimeout(() => {
                        loader.remove();
                        document.body.classList.add('loaded');
                    }, 500);
                }, 200);
            }
        };
        
        // Start loading animation
        setTimeout(updateProgress, 500);
    },

    // Animated counters with formatting
    initCounterAnimations() {
        const counters = document.querySelectorAll('[data-counter]');
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    this.animateCounter(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });
        
        counters.forEach(counter => observer.observe(counter));
    },

    // Counter animation with smooth easing
    animateCounter(element) {
        const target = element.dataset.counter;
        const duration = parseInt(element.dataset.duration) || 2000;
        const finalNumber = parseInt(target.replace(/\D/g, ''));
        const suffix = target.replace(/^\d+/, '');
        
        if (!finalNumber) return;
        
        let startTime = null;
        const startValue = 0;
        
        const ease = (t) => 1 - Math.pow(1 - t, 3);
        
        const animation = (currentTime) => {
            if (startTime === null) startTime = currentTime;
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            
            const currentValue = Math.floor(startValue + (finalNumber - startValue) * ease(progress));
            element.textContent = currentValue.toLocaleString() + suffix;
            
            if (progress < 1) {
                requestAnimationFrame(animation);
            }
        };
        
        requestAnimationFrame(animation);
    },

    // Ripple effect for interactions
    createRipple(event, element) {
        const ripple = document.createElement('span');
        const rect = element.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = event.clientX - rect.left - size / 2;
        const y = event.clientY - rect.top - size / 2;
        
        ripple.className = 'ripple-effect';
        ripple.style.cssText = `
            position: absolute;
            width: ${size}px;
            height: ${size}px;
            left: ${x}px;
            top: ${y}px;
            background: radial-gradient(circle, rgba(210, 105, 30, 0.3) 0%, transparent 70%);
            border-radius: 50%;
            pointer-events: none;
            transform: scale(0);
            animation: ripple-animation 0.6s ease-out;
            z-index: 1000;
        `;
        
        element.style.position = 'relative';
        element.style.overflow = 'hidden';
        element.appendChild(ripple);
        
        setTimeout(() => ripple.remove(), 600);
    }
};

// Enhanced Form Animations
const FormAnimations = {
    init() {
        this.initFloatingLabels();
        this.initInputAnimations();
        this.initFormValidation();
    },

    initFloatingLabels() {
        const formGroups = document.querySelectorAll('.form-group');
        
        formGroups.forEach(group => {
            const input = group.querySelector('input, select, textarea');
            const label = group.querySelector('label');
            
            if (input && label) {
                // Create floating label effect
                input.addEventListener('focus', () => {
                    group.classList.add('focused');
                });
                
                input.addEventListener('blur', () => {
                    if (!input.value) {
                        group.classList.remove('focused');
                    }
                });
                
                input.addEventListener('input', () => {
                    if (input.value) {
                        group.classList.add('has-value');
                    } else {
                        group.classList.remove('has-value');
                    }
                });
                
                // Check initial state
                if (input.value) {
                    group.classList.add('has-value');
                }
            }
        });
    },

    initInputAnimations() {
        const inputs = document.querySelectorAll('input, select, textarea');
        
        inputs.forEach(input => {
            input.addEventListener('focus', () => {
                input.style.transform = 'scale(1.02)';
                input.style.boxShadow = '0 0 0 3px rgba(210, 105, 30, 0.1), 0 4px 12px rgba(139, 69, 19, 0.1)';
            });
            
            input.addEventListener('blur', () => {
                input.style.transform = 'scale(1)';
                input.style.boxShadow = 'none';
            });
        });
    },

    initFormValidation() {
        const forms = document.querySelectorAll('form');
        
        forms.forEach(form => {
            const submitButton = form.querySelector('button[type="submit"]');
            
            if (submitButton) {
                submitButton.addEventListener('click', (e) => {
                    ModernAnimations.createRipple(e, submitButton);
                });
            }
        });
    }
};

// Initialize all animations when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    ModernAnimations.init();
    FormAnimations.init();
});

// Add CSS for animations
const animationStyles = `
<style>
/* Loading Animation */
.modern-loader {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, var(--cream-white) 0%, var(--champagne) 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 10000;
    transition: opacity 0.5s ease-out;
}

.modern-loader.fade-out {
    opacity: 0;
}

.loader-content {
    text-align: center;
}

.fire-spinner {
    position: relative;
    width: 80px;
    height: 80px;
    margin: 0 auto 2rem;
}

.spinner-ring {
    position: absolute;
    width: 100%;
    height: 100%;
    border: 3px solid transparent;
    border-top-color: var(--fire-ember);
    border-radius: 50%;
    animation: fire-spin 1s linear infinite;
}

.spinner-ring:nth-child(2) {
    width: 60px;
    height: 60px;
    top: 10px;
    left: 10px;
    border-top-color: var(--fire-coral);
    animation-duration: 0.8s;
    animation-direction: reverse;
}

.spinner-center {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    font-size: 2rem;
    animation: pulse 2s ease-in-out infinite;
}

.loader-text {
    font-size: 1.2rem;
    color: var(--hearth-brown);
    margin-bottom: 1rem;
    font-weight: 600;
}

.loader-progress {
    width: 200px;
    height: 4px;
    background: rgba(210, 105, 30, 0.2);
    border-radius: 2px;
    overflow: hidden;
    margin: 0 auto;
}

.progress-bar {
    height: 100%;
    background: linear-gradient(90deg, var(--fire-ember), var(--fire-coral));
    width: 0%;
    transition: width 0.3s ease-out;
    border-radius: 2px;
}

@keyframes fire-spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

@keyframes pulse {
    0%, 100% { transform: translate(-50%, -50%) scale(1); }
    50% { transform: translate(-50%, -50%) scale(1.1); }
}

/* Reveal Animations */
.reveal-hidden {
    opacity: 0;
    transform: translateY(30px);
    transition: all 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.animate-reveal {
    opacity: 1;
    transform: translateY(0);
}

/* 3D Card Effects */
.card-3d {
    transition: transform 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    transform-style: preserve-3d;
}

/* Magnetic Button Effects */
.btn-magnetic {
    transition: transform 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

/* Ripple Animation */
@keyframes ripple-animation {
    0% {
        transform: scale(0);
        opacity: 1;
    }
    100% {
        transform: scale(4);
        opacity: 0;
    }
}

/* Form Animations */
.form-group {
    position: relative;
    transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.form-group.focused label,
.form-group.has-value label {
    transform: translateY(-20px) scale(0.85);
    color: var(--fire-ember);
}

/* Glass Morphism */
.glass {
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    background: var(--glass-background);
    border: 1px solid var(--glass-border);
    box-shadow: var(--glass-shadow);
    transition: all 0.4s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

/* Body loaded state */
body.loaded {
    animation: breathe 0.8s ease-out;
}

@keyframes breathe {
    0% { transform: scale(1.01); }
    100% { transform: scale(1); }
}
</style>
`;

// Inject animation styles
document.head.insertAdjacentHTML('beforeend', animationStyles);