async function runCode() {
  const language = document.getElementById("language").value;
  const code = document.getElementById("code").value;
  const outputBox = document.getElementById("output");

  outputBox.textContent = "⏳ Running...";

  try {
    const res = await fetch("/run", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ language, code })
    });

    const data = await res.json();

    if (data.error && data.error.length > 0) {
      outputBox.textContent = "❌ ERROR:\n" + data.error;
    } else {
      outputBox.textContent = "✅ OUTPUT:\n" + data.output;
    }

  } catch (err) {
    outputBox.textContent = "❌ Failed to connect backend.";
  }
}
