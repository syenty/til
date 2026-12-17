# TIL 저장소 작업 규칙

노트는 한국어. 기본 브랜치는 `master`.

## 노트 형식

주제 디렉터리 아래 주제당 md 파일 하나, 파일명은 소문자-하이픈. 페이지 생성기(`scripts/build_site.py`)가 이 구조를 읽으니 순서를 지킨다.

```markdown
# 제목

> 한 줄 요약: 카드에 그대로 나오는 1~2문장

## 핵심 내용

- 글머리표 3~5개, 핵심어는 **굵게**

## 왜 중요한가

- 글머리표 2~4개

## 출처

- [매체: 기사 제목 (YYYY-MM-DD)](URL)
```

README 목차의 `### 분야명` 아래에 항목을 추가한다. 새 디렉터리면 새 `###` 섹션을 만들고, 그 이름이 페이지의 분야 이름이 된다.

## 노트를 추가·수정할 때마다

1. `python3 scripts/build_site.py`로 `site/index.html`을 다시 만들고 같은 PR에 넣는다.
2. 머지 전 PR 파일 목록에 노트, README, `site/index.html`이 다 있는지 확인한다.
3. 머지 후 카드 페이지(Claude 아티팩트 "TIL 노트", slug `6bb70e7b-cd67-49b4-83ed-b164269fedd3`, https://claude.ai/artifact/EJTxEL2UjbjPUPxaz2AfRt)를 갱신한다: `get_artifact`로 현재 version과 read 값을 확인하고, `publish_files`로 master의 `site/index.html`을 `as: index.html`로 같은 slug에 올린다(base_version은 그 version, read가 owner가 아니면 shared_live에 그 값). 제목·아이콘은 넘기지 않고, 새 아티팩트는 만들지 않는다.
