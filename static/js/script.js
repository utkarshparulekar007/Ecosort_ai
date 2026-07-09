const imageInput = document.getElementById("image");
const preview = document.getElementById("preview");

if (imageInput && preview) {
    imageInput.onchange = function () {
        const file = this.files[0];

        if (file) {
            preview.src = URL.createObjectURL(file);
        }
    };
}

const form = document.querySelector("form");
const loader = document.getElementById("loader");
const loadingText = document.getElementById("loadingText");

if (form) {

    form.addEventListener("submit", function (e) {

        e.preventDefault();

        loader.style.display = "flex";

        const steps = [
            "📷 Uploading Image...",
            "🤖 Detecting Waste...",
            "♻ Classifying Waste...",
            "🌍 Generating AI Recommendation...",
            "✅ Preparing Report..."
        ];

        let i = 0;

        const interval = setInterval(() => {

            loadingText.innerHTML = steps[i];

            i++;

            if (i >= steps.length) {
                clearInterval(interval);
            }

        }, 500);

        // Submit after 2.5 seconds
        setTimeout(() => {
            form.submit();
        }, 2500);

    });

}