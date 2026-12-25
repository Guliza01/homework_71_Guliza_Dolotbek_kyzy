function makeRequest(url, method, csrfToken, onload) {
    const xhr = new XMLHttpRequest();
    console.log("origin:", location.origin);
    console.log("localStorage:", localStorage);
    console.log("token:", localStorage.getItem("apiToken"));

    xhr.open(method||'GET', url);
    const apiToken = localStorage.getItem("apiToken");

    if (apiToken) {
        xhr.setRequestHeader(
            "Authorization",
            `Token ${apiToken}`
        );
    }
    xhr.setRequestHeader("X-CSRFToken", csrfToken);
    xhr.onload = onload;
    xhr.send();
}

function onClick(event) {
    event.preventDefault();
    const form = event.currentTarget;
    const postCard = form.closest(".post-card");
    const csrfToken = form.querySelector('[name ="csrfmiddlewaretoken"]').value;

    makeRequest(form.action, form.method, csrfToken, (event) => {
        const xhr = event.target;
        console.log(xhr.status, xhr.response);

        if (xhr.status === 200) {
            const data = JSON.parse(xhr.response);
            postCard.querySelector(".likes_count").textContent =
            `${data.likes_count} отметок "Нравится"`;
        }
    });
}

window.addEventListener('load', ()=>{
    const likes = document.querySelectorAll(".like_button");
    likes.forEach((like)=>{
        like.addEventListener('submit', onClick)
        console.log('LIKE:', like);
    });
})