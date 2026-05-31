function submitQuiz(lessonId) {
  const block = document.querySelector(`.quiz-block[data-lesson="${lessonId}"]`);
  const questions = block.querySelectorAll('.quiz-question');
  const answers = {};
  let allAnswered = true;

  questions.forEach(q => {
    const qid = q.dataset.qid;
    const selected = q.querySelector('input[type="radio"]:checked');
    if (!selected) {
      allAnswered = false;
    } else {
      answers[qid] = parseInt(selected.value);
    }
  });

  if (!allAnswered) {
    const result = document.getElementById(`result-${lessonId}`);
    result.innerHTML = '<p class="quiz-warning">Responde todas las preguntas antes de verificar.</p>';
    return;
  }

  fetch('/api/quiz', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ lesson_id: lessonId, answers })
  })
    .then(r => r.json())
    .then(data => {
      data.results.forEach(r => {
        const q = block.querySelector(`.quiz-question[data-qid="${r.id}"]`);
        q.querySelectorAll('.quiz-option').forEach((label, i) => {
          label.classList.remove('correct', 'incorrect', 'highlight');
          if (i === r.correct_index) label.classList.add('correct');
          const radio = label.querySelector('input');
          if (parseInt(radio.value) === parseInt(radio.value) && radio.checked && !r.correct) {
            label.classList.add('incorrect');
          }
        });
        q.querySelectorAll('input[type="radio"]').forEach(inp => inp.disabled = true);
      });

      const pct = Math.round((data.correct_count / data.total) * 100);
      const result = document.getElementById(`result-${lessonId}`);
      const emoji = pct === 100 ? '🎉' : pct >= 50 ? '👍' : '📖';
      result.innerHTML = `
        <p class="quiz-score ${pct === 100 ? 'perfect' : pct >= 50 ? 'good' : 'retry'}">
          ${emoji} ${data.correct_count} de ${data.total} correctas (${pct}%)
        </p>`;

      block.querySelector('.quiz-submit').disabled = true;
    })
    .catch(() => {
      document.getElementById(`result-${lessonId}`).innerHTML =
        '<p class="quiz-warning">Error al conectar con el servidor.</p>';
    });
}
