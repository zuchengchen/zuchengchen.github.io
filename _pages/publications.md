---
layout: academic-page
title: "Publications"
permalink: /publications/
author_profile: false
---

<div class="academic-page academic-page--archive">
  <header class="academic-page__header">
    <p class="section-kicker">
      <span class="lang-en">Publications</span>
      <span class="lang-zh">论文</span>
    </p>
    <h1>
      <span class="lang-en">Research Publications</span>
      <span class="lang-zh">研究论文</span>
    </h1>
    <p class="lang-en">Published works indexed by INSPIRE with up to 10 authors.</p>
    <p class="lang-zh">INSPIRE 收录的正式出版成果，作者总数不超过 10 人。</p>
    <p>
      <a class="text-link" href="https://inspirehep.net/authors/1324890?ui-citation-summary=true">INSPIRE</a>
      ·
      <a class="text-link" href="https://scholar.google.com/citations?user=orjQzDgAAAAJ&amp;hl=en">Google Scholar</a>
    </p>
  </header>

  {% include base_path %}

  <div class="academic-archive-list">
    {% for post in site.publications reversed %}
      {% include archive-single.html %}
    {% endfor %}
  </div>
</div>
