const motionPreference = window.matchMedia("(prefers-reduced-motion: reduce)");
const motionToggle = document.querySelector(".motion-toggle");
let paused = motionPreference.matches;
function setMotion(value) {
  paused = value;
  document.body.classList.toggle("motion-paused", paused);
  document.body.classList.toggle("js-motion", !paused);
  motionToggle.setAttribute("aria-pressed", String(paused));
  const icon = document.createElement("span");
  icon.setAttribute("aria-hidden", "true");
  icon.textContent = paused ? "▷" : "Ⅱ";
  motionToggle.replaceChildren(paused ? "RESUME MOTION " : "PAUSE MOTION ", icon);
}
setMotion(paused);
motionToggle.addEventListener("click", () => setMotion(!paused));
motionPreference.addEventListener("change", (event) =>
  setMotion(event.matches),
);
if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("seen");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 },
  );
  document
    .querySelectorAll(".reveal")
    .forEach((item) => observer.observe(item));
} else {
  document
    .querySelectorAll(".reveal")
    .forEach((item) => item.classList.add("seen"));
}
const hero = document.querySelector(".hero");
const art = document.querySelector(".hero-image");
hero.addEventListener("pointermove", (event) => {
  if (paused || event.pointerType !== "mouse") return;
  const bounds = hero.getBoundingClientRect();
  art.style.setProperty(
    "--scene-x",
    `${(event.clientX / bounds.width - 0.5) * -14}px`,
  );
  art.style.setProperty(
    "--scene-y",
    `${((event.clientY - bounds.top) / bounds.height - 0.5) * -10}px`,
  );
});
hero.addEventListener("pointerleave", () => {
  art.style.setProperty("--scene-x", "0px");
  art.style.setProperty("--scene-y", "0px");
});
const character = document.querySelector("[data-tilt]");
character.addEventListener("pointermove", (event) => {
  if (paused || event.pointerType !== "mouse") return;
  const bounds = character.getBoundingClientRect();
  character.style.setProperty(
    "--tilt-y",
    `${((event.clientX - bounds.left) / bounds.width - 0.5) * 5}deg`,
  );
  character.style.setProperty(
    "--tilt-x",
    `${((event.clientY - bounds.top) / bounds.height - 0.5) * -5}deg`,
  );
});
character.addEventListener("pointerleave", () => {
  character.style.setProperty("--tilt-y", "0deg");
  character.style.setProperty("--tilt-x", "0deg");
});
const video = document.querySelector("#trailer-video");
const videoButton = document.querySelector(".video-play");
videoButton.addEventListener("click", async () => {
  try {
    await video.play();
    videoButton.hidden = true;
    video.focus();
  } catch {
    videoButton.hidden = true;
    video.focus();
  }
});
video.addEventListener("play", () => {
  videoButton.hidden = true;
});
video.addEventListener("ended", () => {
  videoButton.hidden = false;
});
video.addEventListener(
  "error",
  () => {
    videoButton.hidden = true;
    const message = document.createElement("p");
    message.className = "release-note";
    const link = document.createElement("a");
    link.href = "./assets/hacu-trailer.mp4";
    link.textContent = "Open the HACU trailer";
    message.append("The embedded preview could not load. ", link);
    video.parentElement.append(message);
  },
  { once: true },
);
