window.onload = async function () {
    console.log("JS is running ✔");

    const productDiv = document.getElementById("products");
    if (!productDiv) {
        console.error("Products div not found");
        return;
    }

    try {
        const res = await fetch("/api/v1/products");
        if (!res.ok) {
            throw new Error("API failed: " + res.status);
        }

        const data = await res.json();
        console.log("DATA:", data);

        let html = "";
        data.forEach(p => {
            html += `
            <div style="border:1px solid #ccc; padding:10px; margin:10px;">
                <h3>${p.name}</h3>
                <p>${p.category}</p>
                <p>$${p.price}</p>
            </div>`;
        });

        productDiv.innerHTML = html;

    } catch (err) {
        console.error("Fetch error:", err);
        productDiv.innerHTML = "<p style='color:red;'>Failed to load products</p>";
    }
};
