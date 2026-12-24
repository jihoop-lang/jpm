const locale = new URLSearchParams(location.search).get('lang')
const ko = locale ? locale === 'ko' : navigator.language.startsWith('ko')
const language = document.querySelector('.lang')
language.hidden = false
if (ko) {
  document.documentElement.lang = 'ko'
  for (const el of document.querySelectorAll('[data-ko]')) el.textContent = el.dataset.ko
  language.href = '?lang=en'
  language.lang = 'en'
  document.querySelector('#guide').href = 'https://github.com/jihoop-lang/jpm/blob/main/README.ko.md'
  document.querySelector('#project').href += 'ko/'
}
function keepSection() {
  language.hash = location.hash
}
keepSection()
window.addEventListener('hashchange', keepSection)

let clear
const notice = document.querySelector('#notice')
for (const section of document.querySelectorAll('.install')) {
  const btn = section.querySelector('.copy')
  const code = section.querySelector('pre code')
  const icon = btn.querySelector('use')
  const os = section.querySelector('h2').firstChild.textContent.trim()
  btn.setAttribute('aria-label', ko ? os + ' 설치 명령 복사' : 'Copy ' + os + ' commands')
  btn.hidden = false
  let restore
  btn.onclick = async () => {
    try {
      await navigator.clipboard.writeText(code.textContent)
      icon.setAttribute('href', '#check')
      notice.textContent = ko ? '복사했습니다' : 'Copied'
      clearTimeout(restore)
      restore = setTimeout(() => icon.setAttribute('href', '#copy'), 1600)
    } catch {
      window.getSelection().selectAllChildren(code)
      notice.textContent = ko ? '선택한 명령을 복사하세요' : 'Copy the selected commands'
    }
    clearTimeout(clear)
    clear = setTimeout(() => { notice.textContent = '' }, 2000)
  }
}
