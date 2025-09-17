function validateSSCInput(id, min, max) {
    const value = parseInt(document.getElementById(id).value);
    if (isNaN(value) || value < min || value > max) {
        alert(`Please enter valid marks for ${id} (${min}-${max})`);
        return false;
    }
    return true;
}

function calculateSSCResult() {
    const subjects = [
        ["telugu", 0, 100],
        ["hindi", 0, 100],
        ["english", 0, 100],
        ["maths", 0, 100],
        ["science", 0, 100],
        ["social", 0, 100]
    ];
    let total = 0;
    for (let [id, min, max] of subjects) {
        if (!validateSSCInput(id, min, max)) return;
        total += parseInt(document.getElementById(id).value) || 0;
    }
    const maxTotal = subjects.length * 100;
    const percent = (total / maxTotal) * 100;
    document.getElementById("sscResult").innerHTML =
        `Total Marks: ${total} / ${maxTotal}<br>Percentage: ${percent.toFixed(2)}%`;
}
