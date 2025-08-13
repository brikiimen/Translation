document.getElementById("translateBtn").addEventListener("click", async () => {
    const text = document.getElementById("inputText").value;
    const srcLang = document.getElementById("srcLang").value;
    const tgtLang = document.getElementById("tgtLang").value;

    if (!text.trim()) {
        alert("Veuillez entrer un texte !");
        return;
    }

    const response = await fetch("/translate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, src_lang: srcLang, tgt_lang: tgtLang })
    });

    const data = await response.json();
    document.getElementById("output").innerText = data.translated_text || data.error;
});
