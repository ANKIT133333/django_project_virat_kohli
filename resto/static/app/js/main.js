// (function ($) {
//     "use strict";

//     // Spinner
//     var spinner = function () {
//         setTimeout(function () {
//             if ($('#spinner').length > 0) {
//                 $('#spinner').removeClass('show');
//             }
//         }, 1);
//     };
//     spinner();
    
    
//     // Initiate the wowjs
//     new WOW().init();

document.addEventListener("DOMContentLoaded", () => {
  const slides = document.querySelectorAll("#slider-part .single-slider");
  const prevBtn = document.querySelector("#slider-part .prev");
  const nextBtn = document.querySelector("#slider-part .next");
  const indicators = document.querySelectorAll("#slider-part .slider-indicator");
  const progressBar = document.querySelector("#slider-part .slider-progress");

  let currentIndex = 0;
  let slideInterval;
  const slideDuration = 5000; // 5 seconds

  // Show slide
  function showSlide(index) {
    slides.forEach((slide, i) => {
      slide.classList.toggle("active", i === index);
    });
    indicators.forEach((dot, i) => {
      dot.classList.toggle("active", i === index);
    });

    // Reset and animate progress bar
    progressBar.style.width = "0%";
    setTimeout(() => {
      progressBar.style.transition = `width ${slideDuration}ms linear`;
      progressBar.style.width = "100%";
    }, 50);
  }

  // Next slide
  function nextSlide() {
    currentIndex = (currentIndex + 1) % slides.length;
    showSlide(currentIndex);
  }

  // Previous slide
  function prevSlide() {
    currentIndex = (currentIndex - 1 + slides.length) % slides.length;
    showSlide(currentIndex);
  }

  // Start auto slide
  function startAutoSlide() {
    slideInterval = setInterval(nextSlide, slideDuration);
  }

  // Stop auto slide
  function stopAutoSlide() {
    clearInterval(slideInterval);
  }

  // Event Listeners
  nextBtn.addEventListener("click", () => {
    nextSlide();
    stopAutoSlide();
    startAutoSlide();
  });

  prevBtn.addEventListener("click", () => {
    prevSlide();
    stopAutoSlide();
    startAutoSlide();
  });

  indicators.forEach((dot, i) => {
    dot.addEventListener("click", () => {
      currentIndex = i;
      showSlide(currentIndex);
      stopAutoSlide();
      startAutoSlide();
    });
  });

  // Init
  showSlide(currentIndex);
  startAutoSlide();
});

const multipleItemCarousel = document.querySelector("#testimonialCarousel");

if (multipleItemCarousel) {
  const carouselInner = multipleItemCarousel.querySelector(".carousel-inner");
  const carouselItems = multipleItemCarousel.querySelectorAll(".carousel-item");

  let cardWidth = carouselItems[0].offsetWidth; // ek card ka width
  let scrollPosition = 0;

  const nextBtn = multipleItemCarousel.querySelector(".carousel-control-next");
  const prevBtn = multipleItemCarousel.querySelector(".carousel-control-prev");

  // ✅ Window resize hone par cardWidth update hoga
  window.addEventListener("resize", () => {
    cardWidth = carouselItems[0].offsetWidth;
  });

  // ✅ Next button ek card move karega
  function moveNext() {
    if (scrollPosition < carouselInner.scrollWidth - cardWidth) {
      scrollPosition += cardWidth;
    } else {
      scrollPosition = 0; // reset if reached end
    }
    carouselInner.scrollTo({
      left: scrollPosition,
      behavior: "smooth"
    });
  }

  // ✅ Prev button ek card move karega
  function movePrev() {
    if (scrollPosition > 0) {
      scrollPosition -= cardWidth;
    } else {
      scrollPosition = carouselInner.scrollWidth - cardWidth;
    }
    carouselInner.scrollTo({
      left: scrollPosition,
      behavior: "smooth"
    });
  }

  nextBtn.addEventListener("click", moveNext);
  prevBtn.addEventListener("click", movePrev);

  // ✅ Auto-slide har 3s par
  setInterval(moveNext, 3000);
}

// about part 



