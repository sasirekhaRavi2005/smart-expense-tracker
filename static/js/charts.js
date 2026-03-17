const ctx = document.getElementById('expenseChart');

new Chart(ctx, {
type: 'pie',
data: {
labels: ['Food', 'Travel', 'Shopping', 'Entertainment'],
datasets: [{
label: 'Expenses',
data: [1200, 800, 600, 500]
}]
}
});