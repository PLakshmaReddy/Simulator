document.getElementById('trade-form').addEventListener('submit', function(event) {
    event.preventDefault();

    const security = document.getElementById('security').value;
    const quantity = document.getElementById('quantity').value;
    const price = document.getElementById('price').value;
    const side = document.getElementById('side').value;

    fetch('http://127.0.0.1:5000/trades', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            security: security,
            quantity: parseInt(quantity),
            price: parseFloat(price),
            side: side,
        }),
    })
    .then(response => response.json())
    .then(data => {
        console.log('Success:', data);
        getTrades();
    })
    .catch((error) => {
        console.error('Error:', error);
    });
});

function getTrades() {
    fetch('http://127.0.0.1:5000/trades')
    .then(response => response.json())
    .then(data => {
        const tradeStatusDiv = document.getElementById('trade-status');
        tradeStatusDiv.innerHTML = '';
        data.trades.forEach(trade => {
            const tradeDiv = document.createElement('div');
            tradeDiv.innerHTML = `
                <p>
                    <strong>ID:</strong> ${trade.id}
                    <strong>Security:</strong> ${trade.security}
                    <strong>Quantity:</strong> ${trade.quantity}
                    <strong>Price:</strong> ${trade.price}
                    <strong>Side:</strong> ${trade.side}
                    <strong>Status:</strong> ${trade.status}
                </p>
            `;
            tradeStatusDiv.appendChild(tradeDiv);
        });
    });
}

getTrades();
