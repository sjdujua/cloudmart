async function loadProducts() {
    const res = await fetch("/api/v1/products");
    const data = await res.json();

    let html = "";
    data.forEach(p => {
        html += `
        <div>
            <h3>${p.name}</h3>
            <p>${p.category}</p>
            <p>$${p.price}</p>
        </div>`;
    });

    document.getElementById("products").innerHTML = html;
}

loadProducts();
