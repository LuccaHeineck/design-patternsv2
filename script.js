const API = "http://localhost:5000/api";
let connected = false;

async function checkAPI() {
  try {
    await fetch("http://localhost:5000/");
    connected = true;
    document.getElementById("status").textContent = "🟢 Online";
    document.getElementById("status").className = "status ok";
    updateOrder();
  } catch {
    connected = false;
    document.getElementById("status").textContent = "🔴 Offline";
    document.getElementById("status").className = "status error";
  }
}

async function call(url, data) {
  if (!connected) throw new Error("API offline");
  const res = await fetch(API + url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error((await res.json()).error);
  return res.json();
}

function show(id, text, ok = true) {
  const el = document.getElementById(id);
  el.innerHTML = text;
  el.className = `result ${ok ? "success" : "error"}`;
  el.style.display = "block";
}

function loading(btn) {
  btn.textContent = "Carregando...";
  btn.disabled = true;
  return (text) => {
    btn.textContent = text;
    btn.disabled = false;
  };
}

// Strategy Pattern
async function estimateRoute() {
  const btn = event.target;
  const done = loading(btn);

  try {
    const data = await call("/gps", {
      mode: document.getElementById("gpsMode").value,
      distance: +document.getElementById("gpsDistance").value,
    });

    show(
      "gpsResult",
      `${data.icon} ${data.mode}<br>Tempo: ${data.time_min} min<br>Velocidade: ${data.speed}`
    );
  } catch (e) {
    show("gpsResult", e.message, false);
  }

  done("Calcular");
}

// Decorator Pattern
async function notify() {
  const btn = event.target;
  const done = loading(btn);
  try {
    const channels = [
      ...document.querySelectorAll(".checkboxes input:checked"),
    ].map((c) => c.value);
    const data = await call("/notification", {
      message: document.getElementById("message").value,
      channels,
    });
    show(
      "notifyResult",
      `Enviado: ${data.channels.join(", ")}<br>Custo: R$ ${data.cost.toFixed(
        2
      )}`
    );
  } catch (e) {
    show("notifyResult", e.message, false);
  }
  done("Enviar");
}

// Builder Pattern
async function build() {
  const btn = event.target;
  const done = loading(btn);
  try {
    const checks = [...document.querySelectorAll(".checkboxes input:checked")];
    const data = await call("/report", {
      title: document.getElementById("title").value,
      format: document.getElementById("format").value,
      data_source: document.getElementById("source").value,
      filters: checks
        .filter((c) => c.value.includes("filter"))
        .map((c) => c.value.replace("_filter", "")),
      charts: checks
        .filter((c) => c.value.includes("chart"))
        .map((c) => c.value.replace("_chart", "")),
    });
    show("buildResult", `${data.title}<br>Tempo: ${data.estimated_time} min`);
  } catch (e) {
    show("buildResult", e.message, false);
  }
  done("Gerar");
}

// Adapter Pattern
async function getUser() {
  const btn = event.target;
  const done = loading(btn);
  try {
    const data = await fetch(
      API + "/user/" + document.getElementById("userId").value
    ).then((r) => r.json());
    show(
      "userResult",
      `${data.user.name}<br>${data.user.email}<br>Função: ${data.user.role}`
    );
  } catch (e) {
    show("userResult", e.message, false);
  }
  done("Buscar");
}

// State Pattern
async function action(act) {
  try {
    const data = await call("/order/action", { action: act });
    show("stateResult", data.message, data.success);
    updateOrder();
  } catch (e) {
    show("stateResult", e.message, false);
  }
}

async function reset() {
  try {
    await call("/order/reset", {});
    updateOrder();
    show("stateResult", "Reset OK");
  } catch (e) {
    show("stateResult", e.message, false);
  }
}

async function updateOrder() {
  try {
    const data = await fetch(API + "/order/status").then((r) => r.json());
    document.getElementById("orderState").textContent = data.state;
    document.getElementById("orderState").className = `badge ${data.state}`;

    const labels = {
      confirm: "Confirmar",
      cancel: "Cancelar",
      ship: "Enviar",
      deliver: "Entregar",
    };
    document.getElementById("actions").innerHTML = data.available_actions
      .map(
        (a) =>
          `<button onclick="action('${a}')" style="margin: 5px 5px 5px 0;">${labels[a]}</button>`
      )
      .join("");
  } catch {}
}

// Inicialização
checkAPI();
setInterval(checkAPI, 30000);
