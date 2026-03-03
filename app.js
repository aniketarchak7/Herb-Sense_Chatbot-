const messagesEl = document.getElementById('messages');
const form = document.getElementById('chat-form');
const input = document.getElementById('message');
const imageInput = document.getElementById('image-input');
const preview = document.getElementById('preview');
const previewImg = document.getElementById('preview-img');
const clearImgBtn = document.getElementById('clear-img');

let imageDataURL = null;

function addMessage(text, who='bot') {
  const wrapper = document.createElement('div');
  wrapper.className = `msg ${who}`;
  const avatar = document.createElement('div');
  avatar.className = 'avatar';
  avatar.textContent = who === 'bot' ? '🤖' : '🧑';
  const bubble = document.createElement('div');
  bubble.className = 'bubble';
  bubble.textContent = text;
  wrapper.appendChild(avatar);
  wrapper.appendChild(bubble);
  messagesEl.appendChild(wrapper);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

function addTyping() {
  const wrap = document.createElement('div');
  wrap.className = 'msg bot typing';
  wrap.id = 'typing';
  const avatar = document.createElement('div');
  avatar.className = 'avatar';
  avatar.textContent = '🤖';
  const bubble = document.createElement('div');
  bubble.className = 'bubble typing';
  bubble.textContent = 'typing…';
  wrap.appendChild(avatar);
  wrap.appendChild(bubble);
  messagesEl.appendChild(wrap);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}
function removeTyping() {
  const t = document.getElementById('typing');
  if (t) t.remove();
}

imageInput.addEventListener('change', () => {
  const file = imageInput.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = (e) => {
    imageDataURL = e.target.result;
    previewImg.src = imageDataURL;
    preview.hidden = false;
  };
  reader.readAsDataURL(file);
});

clearImgBtn.addEventListener('click', () => {
  imageInput.value = '';
  imageDataURL = null;
  preview.hidden = true;
  previewImg.src = '';
});

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const text = input.value.trim();
  if (!text && !imageDataURL) return;
  addMessage(text || '[Image]', 'user');
  input.value = '';
  addTyping();

  try {
    const res = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: text, image: imageDataURL })
    });
    const data = await res.json();
    removeTyping();
    addMessage(data.reply, 'bot');
  } catch (err) {
    removeTyping();
    addMessage('Something went wrong. Please try again.', 'bot');
    console.error(err);
  }
});
