# 헬스스니펫랩 (snippet-test)

네이버 구조화 스니펫 노출 구조 테스트용 정적 사이트.

## 구조

```
.
├── index.html                       메인 리스트 페이지
├── diseases/
│   ├── rounded-shoulder.html        라운드숄더증후군
│   ├── text-neck.html               거북목증후군
│   ├── plantar-fasciitis.html       족저근막염
│   └── carpal-tunnel.html           손목터널증후군
├── img/
│   ├── rounded-shoulder.png
│   ├── text-neck.png
│   ├── plantar-fasciitis.png
│   └── carpal-tunnel.png
├── make_images.py                   이미지 재생성 스크립트
├── robots.txt
├── sitemap.xml
└── .nojekyll                        GitHub Pages Jekyll 비활성화
```

## GitHub Pages 배포 후 해야 할 일

1. 모든 파일 안의 `https://kuny12345.github.io/-snippet-test/` 를 실제 발급받은 URL로 일괄 치환.
2. 네이버 서치어드바이저(https://searchadvisor.naver.com)에 사이트 등록.
3. 사이트맵 제출: `sitemap.xml`.
4. URL 수집 요청: 각 서브페이지를 개별 등록.
