const students = [
    {name: "Лев", surname: "Мельников", group: "БСТ2355", marks: [5, 5, 4]},
    {name: "Вера", surname: "Орлова", group: "БСТ2356", marks: [4, 5, 4]},
    {name: "Нина", surname: "Лебедева", group: "БСТ2355", marks: [5, 5, 5]},
    {name: "Тимур", surname: "Власов", group: "БСТ2356", marks: [3, 4, 4]},
    {name: "Роман", surname: "Зорин", group: "БСТ2355", marks: [4, 4, 4]},
    {name: "Алина", surname: "Соколова", group: "БСТ2356", marks: [5, 4, 5]},
];

function average(student) {
    return student.marks.reduce((sum, mark) => sum + mark, 0) / student.marks.length;
}

function filterByGroup(list, group) {
    const key = group.trim().toLocaleUpperCase("ru");
    return key ? list.filter(student => student.group.toLocaleUpperCase("ru") === key) : list;
}

function filterByAverage(list, threshold) {
    return threshold === null ? list : list.filter(student => average(student) > threshold);
}

function printStudents(list) {
    console.table(list.map(student => ({...student, average: average(student).toFixed(2)})));
}

function renderStudents(list) {
    const rows = document.querySelector("#student-rows");
    rows.replaceChildren();
    for (const student of list) {
        const row = rows.insertRow();
        const values = [student.name, student.surname, student.group, student.marks.join(", "), average(student).toFixed(2)];
        for (const value of values) row.insertCell().textContent = value;
    }
    document.querySelector("#count").textContent = "Найдено: " + list.length;
    printStudents(list);
}

const form = document.querySelector("#filters");
if (form) {
    renderStudents(students);
    form.addEventListener("submit", (event) => {
        event.preventDefault();
        const group = document.querySelector("#group").value;
        const raw = document.querySelector("#threshold").value;
        const threshold = raw === "" ? null : Number(raw);
        renderStudents(filterByAverage(filterByGroup(students, group), threshold));
    });
} else {
    printStudents(students);
}
