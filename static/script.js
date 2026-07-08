async function searchSignals() {

    const company = document.getElementById("company").value.trim();
    const keyword = document.getElementById("keyword").value.trim();

    if (!company) {
        alert("Please enter a company name.");
        return;
    }

    document.getElementById("loading").style.display = "block";
    document.getElementById("results").innerHTML = "";
    document.getElementById("summary").innerHTML = "";
    document.getElementById("jsonData").textContent = "";

    try {

        let url = `/signals?company=${encodeURIComponent(company)}`;

        if (keyword) {
            url += `&keyword=${encodeURIComponent(keyword)}`;
        }

        const response = await fetch(url);
        const data = await response.json();

        document.getElementById("loading").style.display = "none";

        // Summary
        document.getElementById("summary").innerHTML = `
            <div class="summary-card">
                <div class="summary-item">
                    <h2>${data.company}</h2>
                    <p>Company</p>
                </div>

                <div class="summary-item">
                    <h2>${data.total_articles}</h2>
                    <p>Articles</p>
                </div>

                <div class="summary-item">
                    <h2>${data.signals_detected}</h2>
                    <p>Signals</p>
                </div>
            </div>
        `;

        let html = "";

        if (data.signals.length === 0) {

            html = `
                <div class="card">
                    <h3>No Hiring Signals Found</h3>
                    <p>No matching hiring news was found.</p>
                </div>
            `;

        } else {

            data.signals.forEach(signal => {

                html += `
                    <div class="card">

                        <h3>${signal.company}</h3>

                        <p><strong>Confidence:</strong> ${signal.confidence}</p>

                        <p><strong>Score:</strong> ${signal.signal_score}</p>

                        <p><strong>Keywords:</strong>
                            ${signal.matched_keywords.join(", ")}
                        </p>

                        <p><strong>Hiring Numbers:</strong>
                            ${signal.hiring_numbers.join(", ")}
                        </p>

                        <p><strong>Reason:</strong>
                            ${signal.reason}
                        </p>

                        <p>
                            <a href="${signal.source_url}" target="_blank">
                                View Article
                            </a>
                        </p>

                    </div>
                `;
            });

        }

        document.getElementById("results").innerHTML = html;

        document.getElementById("jsonData").textContent =
            JSON.stringify(data, null, 4);

    }
    catch (error) {

        document.getElementById("loading").style.display = "none";

        alert("Error fetching data.");
        console.error(error);

    }

}