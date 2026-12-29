const garden = document.querySelector("#garden");
const scene = document.querySelector("#scene");
const openButton = document.querySelector("#open-garden");
const backButton = document.querySelector("#back");
const caption = document.querySelector("#caption");
const hint = document.querySelector("#hint");

const scenes = {
  lily: {
    source: "media/lily.mp4?v=4",
    caption: "A little lily, opening just for you.",
    hint: "A meadow is waiting beyond the bloom.",
  },
  meadow: {
    source: "media/meadow.mp4?v=4",
    caption: "The whole world is in bloom.",
    hint: "A garden of lilies, just for you.",
  },
};

let currentScene = "lily";

function playScene(name) {
  if (name === currentScene && scene.src) return;
  currentScene = name;
  const next = scenes[name];
  scene.pause();
  scene.src = next.source;
  scene.load();
  garden.classList.add("is-transitioning");
  caption.textContent = next.caption;
  hint.textContent = next.hint;
  garden.classList.toggle("is-wide", name === "meadow");
  openButton.hidden = name === "meadow";
  backButton.hidden = name !== "meadow";

  const playback = scene.play();
  if (playback) {
    playback.catch(() => {
      garden.classList.remove("is-transitioning");
      hint.textContent = "Tap the play button to start the animation.";
    });
  }
}

openButton.addEventListener("click", () => playScene("meadow"));
backButton.addEventListener("click", () => playScene("lily"));
scene.addEventListener("click", () => {
  if (currentScene === "lily") playScene("meadow");
});
scene.addEventListener("error", () => {
  garden.classList.remove("is-transitioning");
  garden.classList.add("has-error");
  caption.textContent = "The animation video could not be loaded.";
  hint.textContent = "Use Back to one lily, or check the local video file.";
});
scene.addEventListener("playing", () => {
  garden.classList.remove("is-transitioning");
  garden.classList.remove("has-error");
});

scene.src = scenes.lily.source;
scene.play().catch(() => {
  hint.textContent = "Tap the play button to start the animation.";
});
