# jpm

[English](README.md) · [jihoop](https://github.com/jihoop-lang/jihoop) · [Jihoop Script](https://github.com/jihoop-lang/jihoop-script)

두 언어로 만든 프로그램을 리눅스 명령으로 설치합니다.
`jpm`을 실행하면 [tui](https://github.com/jihoop-lang/tui)로 만든
프로그램 목록이 열립니다. 목록은 오프라인에서도 볼 수 있습니다.

## 시작하기

x86-64 또는 AArch64 리눅스, UTF-8 터미널, Git,
[jihoop 0.9.0](https://jihoop-lang.github.io/jihoop/#install)이 필요합니다.
`.jhps` 프로그램을 설치하려면
[Jihoop Script](https://jihoop-lang.github.io/jihoop-script/#install)도 준비하세요.
첫 빌드에서 [잠금 파일](jihoop.lock)에 기록된 의존성 두 개를 받습니다.

```sh
./dev
JPM_LANG=ko out/jpm
```

| 키 | 동작 |
| --- | --- |
| ↑ ↓ 또는 j k | 프로그램 선택 |
| Tab | 전체 목록과 설치 목록 전환 |
| / | 이름, 설명, 컴파일러 검색. Enter로 적용하고 Esc로 지웁니다. |
| a | 로컬 경로나 Git URL 입력 또는 붙여넣기 |
| Enter | 선택한 프로그램 설치 또는 업데이트 |
| r | 삭제 |
| y, n | 작업 확인, 취소 |
| x | 관리 화면을 닫고 선택한 프로그램 실행 |
| l | 한국어와 영어 전환 |
| ?, q | 도움말, 종료 |

이 저장소에서 jpm 자체도 설치할 수 있습니다. 나중에 업데이트하려면
저장소를 그대로 두세요.

```sh
export PATH="$HOME/.local/bin:$PATH"
out/jpm install .
jpm search
jpm install jtop
printf '사과 배 사과\n' | jpm run jtop
jpm list
jpm info jtop
jpm update jtop
jpm remove jtop
```

`jtop`은 입력을 읽고 `사과 2`와 `배 1`을 출력합니다.
설치할 때 컴파일하므로 실행할 때 컴파일러가 필요하지 않습니다.
`jpm run 이름 -- 인자`는 설치 경로가 PATH에 없어도 동작합니다.

## 내 프로그램 설치하기

```sh
jpm install ./my-project
jpm install ./hello.jhp --name greet
jpm install ./report.jhps
jpm install https://github.com/jihoop-lang/tui.git --branch main
jpm run tui -- --version
```

디렉터리와 Git 저장소에서는 `jihoop.jihoop`의 이름, 버전과 진입점을
읽습니다. 원하는 파일은 `--entry 상대경로`로 지정합니다. 단일 파일의
기본 명령 이름은 확장자를 뺀 파일명입니다. `--name 이름`으로 바꿀 수
있습니다. 카탈로그와 이름이 같은 폴더는 `./이름`으로 지정하세요.

HTTPS 또는 절대 경로의 `file:///` Git URL을 지원합니다. 기본값은 원격
HEAD이며 `--branch`, `--tag`, `--rev` 중 하나로 선택할 수 있습니다.
`jpm update 이름`은 설치할 때 기록한 원본을 다시 빌드합니다.
`--rev`로 고정한 커밋은 바뀌지 않습니다. 설치와 업데이트에
`--offline`을 붙이면 캐시된 의존성을 사용합니다. 오프라인으로 Git
저장소를 처음 설치할 때는 캐시에 있는 커밋을 `--rev`로 지정하세요.
오프라인 업데이트에는 설치된 커밋을 씁니다.

일반 빌드와 마찬가지로 컴파일러가 의존성을 가져오고 잠금 파일을
기록할 수 있습니다. 설치한 명령은 내 계정의 권한으로 실행되므로
신뢰할 수 있는 소스만 설치하세요.

## 설정

- `JPM_PREFIX`에 설치할 절대 경로를 지정합니다. 기본값은
  `$HOME/.local`입니다. `bin/`에 만드는 링크는 `share/jpm/apps/이름/`의
  실행 파일을 가리킵니다. 새 빌드가 성공하면 실행 파일과 설치 기록을
  한 번에 교체합니다. 삭제해도 원본과 `share/jpm/sources/`의 Git 캐시는 남습니다.
- `JIHOOP`, `JIHOOP_SCRIPT`로 컴파일러를 지정할 수 있습니다. 기본적으로
  jpm 실행 파일 옆과 PATH에서 찾습니다. `./dev`는 같은 상위 폴더에 있는
  두 컴파일러의 빌드도 인식합니다.
- `JPM_LANG=ko` 또는 `JPM_LANG=en`으로 첫 화면의 언어를 선택합니다.
- `JPM_CATALOG`에 로컬 파일을 지정하면 기본 목록을 대체합니다.
  상대 경로는 목록 파일을 기준으로 해석합니다.

```text
app "hello" path "./hello.jhp" about "Say hello" ko "인사하기"
app "report" path "./tools" entry "sales.jhps" about "매출 집계"
app "palette" git "https://github.com/jihoop-lang/tui.git" branch "main"
```

Python 3으로 `./dev test`를 실행하면 임시 설치 경로에서 명령줄,
로컬 Git, 가상 터미널을 검사합니다. Script 테스트에는
`jihoop-script`가 필요합니다.

[Apache 2.0 라이선스](LICENSE)
