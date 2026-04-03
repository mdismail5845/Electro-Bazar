document.addEventListener("DOMContentLoaded", function () {
    const baseURL = "https://bdapis.vercel.app/geo/v2.0";

    const divisionEl = document.querySelector("select[name='division']");
    const districtEl = document.querySelector("select[name='district']");
    const upazilaEl = document.querySelector("select[name='upazila']");
    const unionEl = document.querySelector("select[name='union']");

    // Fetch divisions
    fetch(`${baseURL}/divisions`)
        .then(res => res.json())
        .then(data => {
            data.forEach(d => {
                const option = document.createElement("option");
                option.value = d.id;
                option.textContent = d.name;
                divisionEl.appendChild(option);
            });
        });

    // When division changes, load districts
    divisionEl.addEventListener("change", function () {
        const divisionId = this.value;
        districtEl.innerHTML = `<option value="">Select District</option>`;
        upazilaEl.innerHTML = `<option value="">Select Upazila</option>`;
        unionEl.innerHTML = `<option value="">Select Union</option>`;

        if (!divisionId) return;

        fetch(`${baseURL}/districts/${divisionId}`)
            .then(res => res.json())
            .then(data => {
                data.forEach(d => {
                    const option = document.createElement("option");
                    option.value = d.id;
                    option.textContent = d.name;
                    districtEl.appendChild(option);
                });
            });
    });

    // When district changes, load upazilas
    districtEl.addEventListener("change", function () {
        const districtId = this.value;
        upazilaEl.innerHTML = `<option value="">Select Upazila</option>`;
        unionEl.innerHTML = `<option value="">Select Union</option>`;

        if (!districtId) return;

        fetch(`${baseURL}/upazilas/${districtId}`)
            .then(res => res.json())
            .then(data => {
                data.forEach(d => {
                    const option = document.createElement("option");
                    option.value = d.id;
                    option.textContent = d.name;
                    upazilaEl.appendChild(option);
                });
            });
    });

    // When upazila changes, load unions
    upazilaEl.addEventListener("change", function () {
        const upazilaId = this.value;
        unionEl.innerHTML = `<option value="">Select Union</option>`;

        if (!upazilaId) return;

        fetch(`${baseURL}/unions/${upazilaId}`)
            .then(res => res.json())
            .then(data => {
                data.forEach(d => {
                    const option = document.createElement("option");
                    option.value = d.id;
                    option.textContent = d.name;
                    unionEl.appendChild(option);
                });
            });
    });
});