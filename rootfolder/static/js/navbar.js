document.addEventListener('DOMContentLoaded', () => {
  const wrapper = document.getElementById('nav-wrapper');
  const navbar = document.getElementById('site-navbar');
  if (!wrapper || !navbar) return;

  const wrapperTop = [
    'pt-0', 'px-0', 'bg-white/70', 'backdrop-blur-sm',
  ];
  const wrapperScrolled = [
    'pt-3', 'px-4', 'bg-transparent', 'border-b-0', 'border-transparent'
  ];

  const navTop = [
    'w-full', 'max-w-7xl', 'px-6', 'py-2', 'rounded-none', 'shadow-none', 'bg-transparent'
  ];
  const navScrolled = [
    'w-[94%]', 'max-w-5xl', 'px-3', 'py-1.5', 'rounded-full',
    'bg-white/70',
    'shadow-[0_12px_32px_rgba(15,23,42,0.14)]'
  ];

  function updateNavbar() {
    const isScrolled = window.scrollY > 24;

    wrapperTop.forEach(cls => wrapper.classList.toggle(cls, !isScrolled));
    wrapperScrolled.forEach(cls => wrapper.classList.toggle(cls, isScrolled));

    navTop.forEach(cls => navbar.classList.toggle(cls, !isScrolled));
    navScrolled.forEach(cls => navbar.classList.toggle(cls, isScrolled));
  }

  window.addEventListener('scroll', updateNavbar, { passive: true });
  updateNavbar();
});