const locale = new URLSearchParams(location.search).get('lang')
const ko = locale ? locale === 'ko' : navigator.language.startsWith('ko')
const search = document.querySelector('input')
if (ko) {
  document.documentElement.lang = 'ko'
  for (const el of document.querySelectorAll('[data-ko]')) el.textContent = el.dataset.ko
  const link = document.querySelector('.lang')
  link.href = '?lang=en'
  link.lang = 'en'
  search.placeholder = '패키지 검색'
  search.setAttribute('aria-label', search.placeholder)
  const guide = 'https://github.com/jihoop-lang/jpm/blob/main/README.ko.md'
  document.querySelector('#guide').href = guide
  document.querySelector('#desktop').href = guide + '#macos와-windows에-설치하기'
  document.querySelector('#start a').href += '?lang=ko'
}
search.hidden = false
search.oninput = () => {
  const text = search.value.toLowerCase().trim()
  let found = false
  for (const item of document.querySelectorAll('li')) {
    item.hidden = !item.textContent.toLowerCase().includes(text)
    if (!item.hidden) found = true
  }
  document.querySelector('#empty').hidden = found
}
let clear
const notice = document.querySelector('#notice')
for (const btn of document.querySelectorAll('.copy')) {
  const code = btn.querySelector('code').textContent
  const icon = btn.querySelector('use')
  btn.setAttribute('aria-label', (ko ? '명령 복사 ' : 'Copy command ') + code)
  let restore
  btn.onclick = async () => {
    try {
      await navigator.clipboard.writeText(code)
      icon.setAttribute('href', '#check')
      notice.textContent = ko ? '복사했습니다' : 'Copied'
      clearTimeout(restore)
      clearTimeout(clear)
      restore = setTimeout(() => icon.setAttribute('href', '#copy'), 1600)
      clear = setTimeout(() => { notice.textContent = '' }, 1600)
    } catch { window.prompt(ko ? '명령 복사' : 'Copy command', code) }
  }
}
