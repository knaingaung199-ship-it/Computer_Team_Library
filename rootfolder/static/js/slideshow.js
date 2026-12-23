// Slide Show ထားစော် home hero image ကို

    const slides = document.querySelectorAll('.slide');

    let currentIndex = 0;

    setInterval(() => {

        // လက်ရှိပုံကို မှိန်ပျောက်စေမယ်
        slides[currentIndex].classList.remove('opacity-100');
        slides[currentIndex].classList.add('opacity-0');

        // နောက်ပုံကို ရွေးမယ်
        currentIndex = (currentIndex + 1) % slides.length;

        // နောက်ပုံကို ဖြည်းဖြည်းချင်း လင်းလာစေမယ်
        slides[currentIndex].classList.remove('opacity-0');
        slides[currentIndex].classList.add('opacity-100');

    }, 4000);
