
    const menu = document.getElementById('menu');
    const closeMenu = document.getElementById('close-menu');
    const openMenu = document.getElementById('open-menu');

    openMenu.addEventListener('click', () => {
        menu.classList.remove('max-md:-left-full');
        menu.classList.add('max-md:left-0');
    });

    function closeNavbar() {
        menu.classList.remove('max-md:left-0');
        menu.classList.add('max-md:-left-full');
    }

    closeMenu.addEventListener('click', () => {
        closeNavbar();   
    });
