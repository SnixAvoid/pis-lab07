const students = [
    {name: "Лев", surname: "Мельников", group: "БСТ2355", marks: [5, 5, 4]},
    {name: "Вера", surname: "Орлова", group: "БСТ2356", marks: [4, 5, 4]},
    {name: "Нина", surname: "Лебедева", group: "БСТ2355", marks: [5, 5, 5]},
    {name: "Тимур", surname: "Власов", group: "БСТ2356", marks: [3, 4, 4]},
    {name: "Роман", surname: "Зорин", group: "БСТ2355", marks: [4, 4, 4]},
    {name: "Алина", surname: "Соколова", group: "БСТ2356", marks: [5, 4, 5]},
];

function average(student) {
    let sum = 0;
    for (const mark of student.marks) {
        sum += mark;
    }
    return sum / student.marks.length;
}

function filterByGroup(list, group) {
    const result = [];
    for (const student of list) {
        if (student.group === group) {
            result.push(student);
        }
    }
    return result;
}

function filterByAverage(list, threshold) {
    const result = [];
    for (const student of list) {
        if (average(student) > threshold) {
            result.push(student);
        }
    }
    return result;
}

function showStudents(list) {
    const rows = document.querySelector("#student-rows");
    rows.textContent = "";
    for (const student of list) {
        const row = rows.insertRow();
        row.insertCell().textContent = student.name;
        row.insertCell().textContent = student.surname;
        row.insertCell().textContent = student.group;
        row.insertCell().textContent = student.marks.join(", ");
        row.insertCell().textContent = average(student).toFixed(2);
    }
    document.querySelector("#count").textContent = "Найдено: " + list.length;
    console.table(list);
}

const form = document.querySelector("#filters");
if (form) {
    showStudents(students);
    form.addEventListener("submit", function (event) {
        event.preventDefault();
        const group = document.querySelector("#group").value.trim().toUpperCase();
        const threshold = document.querySelector("#threshold").value;
        let result = students;
        if (group !== "") {
            result = filterByGroup(result, group);
        }
        if (threshold !== "") {
            result = filterByAverage(result, Number(threshold));
        }
        showStudents(result);
    });
} else {
    console.table(students);
}
