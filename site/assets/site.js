const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#main-navigation');
function closeMenu() {
  menuButton?.setAttribute('aria-expanded', 'false');
  menuButton?.setAttribute('aria-label', 'Open navigation');
  navigation?.classList.remove('is-open');
}
menuButton?.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') !== 'true';
  menuButton.setAttribute('aria-expanded', String(open));
  menuButton.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
  navigation.classList.toggle('is-open', open);
});
navigation?.addEventListener('click', (event) => { if (event.target.closest('a,button')) closeMenu(); });
document.addEventListener('keydown', (event) => { if (event.key === 'Escape') closeMenu(); });

const planner = document.querySelector('#planner');
const result = document.querySelector('#goal-result');
const goals = {
  curious: { title: 'Start with a little perspective.', description: 'You don’t need an exit date to begin understanding your business.', steps: ['Learn what a preliminary valuation can—and cannot—tell you.', 'Think about what you would like to understand about your business.', 'Write down one question you would ask a business advisor.'], href: '/guides/understanding-value/', link: 'Understand the starting point' },
  planning: { title: 'Put your priorities on paper.', description: 'Give yourself space to consider what you want your next chapter to look like.', steps: ['Write down what matters to you: time, family, your team, or a new challenge.', 'Gather the business records you would want to discuss with an advisor.', 'Consider your preferred timing, without committing to a sale.'], href: '/guides/planning-ahead/', link: 'Explore the planning guide' },
  ready: { title: 'Prepare for a useful conversation.', description: 'A little preparation can help you explain your goals and ask better questions.', steps: ['Summarize your business, your role, and why you are considering a transition.', 'Note your questions about timing, confidentiality, and the advisory process.', 'Ask a qualified advisor what information they need for a closer assessment.'], href: '/guides/advisor-conversation/', link: 'Prepare for the conversation' }
};
function selectGoal(key) {
  const goal = goals[key] || goals.curious;
  document.querySelectorAll('[data-select-goal]').forEach(button => button.setAttribute('aria-pressed', String(goals[button.dataset.selectGoal] === goal)));
  if (!result) return;
  result.replaceChildren();
  const title = document.createElement('h3'); title.textContent = goal.title;
  const description = document.createElement('p'); description.textContent = goal.description;
  const list = document.createElement('ul');
  goal.steps.forEach(step => { const item = document.createElement('li'); item.textContent = step; list.append(item); });
  const link = document.createElement('a'); link.className = 'button'; link.href = goal.href; link.textContent = goal.link;
  result.append(title, description, list, link);
}
let opener;
document.querySelectorAll('[data-open="planner"]').forEach(button => {
  button.addEventListener('click', () => {
    opener = button;
    selectGoal(button.dataset.goal || 'curious');
    planner.showModal();
    document.body.classList.add('dialog-open');
  });
});
document.querySelectorAll('[data-select-goal]').forEach(button => button.addEventListener('click', () => selectGoal(button.dataset.selectGoal)));
document.querySelector('.dialog-close')?.addEventListener('click', () => planner.close());
planner?.addEventListener('close', () => { document.body.classList.remove('dialog-open'); opener?.focus(); });
planner?.addEventListener('keydown', event => {
  if (event.key !== 'Tab') return;
  const controls = [...planner.querySelectorAll('button:not([disabled]), a[href]')];
  const first = controls[0];
  const last = controls.at(-1);
  if (event.shiftKey && document.activeElement === first) {
    event.preventDefault(); last?.focus();
  } else if (!event.shiftKey && document.activeElement === last) {
    event.preventDefault(); first?.focus();
  }
});
planner?.addEventListener('click', event => {
  const box = planner.getBoundingClientRect();
  if (event.target === planner && (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom)) planner.close();
});
