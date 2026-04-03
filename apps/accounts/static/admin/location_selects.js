document.addEventListener('DOMContentLoaded', () => {

    // Fixed: Changed element IDs to match Django's auto-generated IDs
    const divEl = document.getElementById('id_division');
    const distEl = document.getElementById('id_district');
    const upazEl = document.getElementById('id_upazila');
    const unionEl = document.getElementById('id_union');

    if (!divEl || !distEl || !upazEl || !unionEl) return;

    async function fetchData(url) {
        try {
            const res = await fetch(url);
            const json = await res.json();
            return json.data || [];
        } catch (err) {
            console.error("API error:", err);
            return [];
        }
    }

    // ================= DIVISION =================
    (async () => {
        const divisions = await fetchData('https://bdapis.vercel.app/geo/v2.0/divisions');

        divEl.innerHTML = '<option value="">Select Division</option>';

        divisions.forEach(d => {
            const opt = document.createElement('option');
            opt.value = d.id;
            opt.textContent = d.name;
            divEl.appendChild(opt);
        });
    })();

    // ================= DISTRICT =================
    divEl.addEventListener('change', async () => {
        const divId = divEl.value;

        distEl.innerHTML = '<option>Loading...</option>';
        upazEl.innerHTML = '<option value=""></option>';
        unionEl.innerHTML = '<option value=""></option>';

        if (!divId) {
            distEl.innerHTML = '<option value="">Select District</option>';
            return;
        }

        const districts = await fetchData(
            `https://bdapis.vercel.app/geo/v2.0/districts/${divId}`
        );

        distEl.innerHTML = '<option value="">Select District</option>';

        districts.forEach(d => {
            const opt = document.createElement('option');
            opt.value = d.id;
            opt.textContent = d.name;
            distEl.appendChild(opt);
        });
    });

    // ================= UPAZILA =================
    distEl.addEventListener('change', async () => {
        const distId = distEl.value;

        upazEl.innerHTML = '<option>Loading...</option>';
        unionEl.innerHTML = '<option value=""></option>';

        if (!distId) {
            upazEl.innerHTML = '<option value="">Select Upazila</option>';
            return;
        }

        const upazilas = await fetchData(
            `https://bdapis.vercel.app/geo/v2.0/upazilas/${distId}`
        );

        upazEl.innerHTML = '<option value="">Select Upazila</option>';

        upazilas.forEach(u => {
            const opt = document.createElement('option');
            opt.value = u.id;
            opt.textContent = u.name;
            upazEl.appendChild(opt);
        });
    });

    // ================= UNION =================
    upazEl.addEventListener('change', async () => {
        const upazId = upazEl.value;

        unionEl.innerHTML = '<option>Loading...</option>';

        if (!upazId) {
            unionEl.innerHTML = '<option value="">Select Union</option>';
            return;
        }

        const unions = await fetchData(
            `https://bdapis.vercel.app/geo/v2.0/unions/${upazId}`
        );

        unionEl.innerHTML = '<option value="">Select Union</option>';

        unions.forEach(u => {
            const opt = document.createElement('option');
            opt.value = u.id;
            opt.textContent = u.name;
            unionEl.appendChild(opt);
        });
    });
    if (divEl.value) {
        // Trigger change event if there's already a selected value
        divEl.dispatchEvent(new Event('change'));
    }
});