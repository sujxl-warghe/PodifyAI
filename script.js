const btn = document.getElementById("btn");
const input = document.getElementById("inputText");
const loader = document.getElementById("loader");
const resultBox = document.getElementById("resultBox");
const result = document.getElementById("result");

btn.addEventListener("click", async () => {
    if (!input.value.trim()) {
        alert("Please enter some text!");
        return;
    }

    loader.style.display = "block";
    resultBox.style.display = "none";

    let res = await fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json"},
        body: JSON.stringify({ text: input.value })
    });

    let data = await res.json();

    loader.style.display = "none";

    result.innerText = data.summary;
    resultBox.style.display = "block";
});
