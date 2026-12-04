<img src="assets/banner.svg" alt="Vibhu Mishra: backend developer, data engineer and AI agent developer" width="100%">

<p align="center">
  <a href="https://vibhuthespeedst.github.io"><img src="https://img.shields.io/badge/Portfolio-2148C9?style=for-the-badge" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/vibhu-mishra-61a261264"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
  <a href="mailto:vibhucr07@gmail.com"><img src="https://img.shields.io/badge/Email-vibhucr07%40gmail.com-13222B?style=for-the-badge" alt="Email: vibhucr07@gmail.com"></a>
</p>

I work at [314e Corporation](https://www.314e.com/) on healthcare data: an MCP server and an AI agent that write and check SQL, a knowledge graph of an EMR's data dictionary, and SQL and PL/SQL on Cerner Millennium mapped to FHIR. In my free time I fix bugs in open source, mostly in Go.

### Open source

<a href="https://github.com/search?q=author%3Avibhuthespeedst+is%3Apr+is%3Amerged+-user%3Arajeshrajeshrajesh+-user%3Avibhuthespeedst&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Avibhuthespeedst%20is%3Apr%20is%3Amerged%20-user%3Arajeshrajeshrajesh%20-user%3Avibhuthespeedst&label=merged%20PRs&color=8957e5&style=for-the-badge" alt="Merged pull requests"></a>
<a href="https://github.com/search?q=author%3Avibhuthespeedst+is%3Apr+is%3Aopen+-user%3Avibhuthespeedst&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Avibhuthespeedst%20is%3Apr%20is%3Aopen%20-user%3Avibhuthespeedst&label=in%20review&color=d29922&style=for-the-badge" alt="Pull requests in review"></a>

| Project | Merged | What I fixed |
|---|:-:|---|
| <img src="https://github.com/wso2.png?size=40" width="20" align="center" alt=""> [wso2/fhir-server](https://github.com/wso2/fhir-server/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged) | <img src="https://img.shields.io/github/issues-search?query=repo%3Awso2%2Ffhir-server%20author%3Avibhuthespeedst%20is%3Apr%20is%3Amerged&label=merged&color=8957e5&style=flat-square" alt="merged"> | FHIR R4 conformance in search and writes: bad dates and numbers return 400 instead of wrong results, `LIKE` wildcards are escaped, an `If-None-Exist` that can't be evaluated no longer creates a duplicate, `_count=0`, paging links, `Prefer` and `Last-Modified` headers, XML parsing |
| <img src="https://github.com/uutils.png?size=40" width="20" align="center" alt=""> [uutils/coreutils](https://github.com/uutils/coreutils/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged) | <img src="https://img.shields.io/github/issues-search?query=repo%3Auutils%2Fcoreutils%20author%3Avibhuthespeedst%20is%3Apr%20is%3Amerged&label=merged&color=8957e5&style=flat-square" alt="merged"> | Filename quoting, base58 decoding, `od` size suffixes |
| <img src="https://github.com/gophercloud.png?size=40" width="20" align="center" alt=""> [gophercloud](https://github.com/gophercloud/gophercloud/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged) | <img src="https://img.shields.io/github/issues-search?query=repo%3Agophercloud%2Fgophercloud%20author%3Avibhuthespeedst%20is%3Apr%20is%3Amerged&label=merged&color=8957e5&style=flat-square" alt="merged"> | Timestamps on networking resources, URL-escaped tags, empty router names |
| <img src="https://github.com/apache.png?size=40" width="20" align="center" alt=""> [apache/iceberg-python](https://github.com/apache/iceberg-python/pull/4161) | <img src="https://img.shields.io/github/issues-search?query=repo%3Aapache%2Ficeberg-python%20author%3Avibhuthespeedst%20is%3Apr%20is%3Amerged&label=merged&color=8957e5&style=flat-square" alt="merged"> | Scans that select no columns now keep the table's row count |
| <img src="https://github.com/openeverest.png?size=40" width="20" align="center" alt=""> [openeverest](https://github.com/openeverest/openeverest/pull/3494) | <img src="https://img.shields.io/github/issues-search?query=repo%3Aopeneverest%2Fopeneverest%20author%3Avibhuthespeedst%20is%3Apr%20is%3Amerged&label=merged&color=8957e5&style=flat-square" alt="merged"> | Restoring from another instance's backup now needs read access to it |

<details>
<summary><b>Pull requests in review</b></summary>
<br>

- [apache/datafusion #27840](https://github.com/apache/datafusion/pull/27840): `flatten` no longer returns values hidden behind a NULL inner list
- [openeverest/openeverest-operator #995](https://github.com/openeverest/openeverest-operator/pull/995): reject PostgreSQL schedules that share a backup storage
- [openeverest/openeverest #3796](https://github.com/openeverest/openeverest/pull/3796): reject namespace-scoped references in ClusterInstancePresets
- [Infisical/go-sdk #82](https://github.com/Infisical/go-sdk/pull/82): renew instead of re-authenticating when `accessTokenMaxTTL` is 0
- [Infisical/kubernetes-operator #148](https://github.com/Infisical/kubernetes-operator/pull/148): log in again instead of replaying the auto-created service account token
- [mariadb-operator #2012](https://github.com/mariadb-operator/mariadb-operator/pull/2012) and [#2005](https://github.com/mariadb-operator/mariadb-operator/pull/2005): a `--reconcile-timeout` flag, and Helm release Secrets kept out of the controller cache
- [wso2/fhir-server #130](https://github.com/wso2/fhir-server/pull/130) and [#127](https://github.com/wso2/fhir-server/pull/127), [uutils/coreutils #15851](https://github.com/uutils/coreutils/pull/15851)

</details>

### Projects

<table>
<tr>
<td width="50%" valign="top">
<b><a href="https://github.com/vibhuthespeedst/repograph">repograph</a></b><br>
<sub>Go · CLI</sub>
<p>Ask a Go repo what a change will affect. It builds a graph of functions, HTTP routes, tables and tests from the source.</p>
</td>
<td width="50%" valign="top">
<b><a href="https://github.com/vibhuthespeedst/DataWiz">DataWiz</a></b> · <a href="https://datawiz-kkttx4i4oy5w38jueeggo9.streamlit.app/">live app</a><br>
<sub>Python · AI agent · Gemini</sub>
<p>A tool-calling agent for CSV and Excel files. Gemini calls pandas tools, so the numbers come from the data.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b><a href="https://github.com/vibhuthespeedst/Code-Prediction">ICD-11 Clinical Coder</a></b><br>
<sub>Python · LLM pipeline · healthcare</sub>
<p>Codes clinical notes in any language. The model can only pick from a shortlist of WHO codes, and every pick is checked.</p>
</td>
<td width="50%" valign="top">
<b><a href="https://github.com/vibhuthespeedst/fhir-mapper">Interop Mapper</a></b><br>
<sub>Python · JavaScript · FHIR</sub>
<p>An offline FHIR dictionary. Find where a field goes and how it changed between R4, R4B and R5.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<b><a href="https://github.com/vibhuthespeedst/Crypto-Market-Data-Pipeline">Crypto Market Data Pipeline</a></b><br>
<sub>PySpark · Databricks · team project</sub>
<p>CoinGecko to Bronze, Silver and Gold Delta tables on Databricks.</p>
</td>
<td width="50%" valign="top">
<b><a href="https://vibhuthespeedst.github.io">More on my portfolio</a></b><br>
<sub>vibhuthespeedst.github.io</sub>
<p>How each project works, plus Vibnex and FinTrack.</p>
</td>
</tr>
</table>

### Tools I use

<img src="https://skillicons.dev/icons?i=go,py,ts,rust,postgres,docker,kubernetes,azure,gcp,githubactions,fastapi,flask,nextjs&perline=13" alt="Go, Python, TypeScript, Rust, PostgreSQL, Docker, Kubernetes, Azure, GCP, GitHub Actions, FastAPI, Flask, Next.js">

Also Oracle, SQL Server and Snowflake (PL/SQL, T-SQL), PySpark, Databricks, Airflow, and MCP, RAG, LangChain and the Gemini, Claude and OpenAI APIs.

<a href="https://leetcode.com/vib_"><img src="https://img.shields.io/badge/LeetCode-1809-FFA116?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode 1809"></a>
<a href="https://codeforces.com/profile/zeus75"><img src="https://img.shields.io/badge/Codeforces-Pupil-1F8ACB?style=flat-square&logo=codeforces&logoColor=white" alt="Codeforces Pupil"></a>
<img src="https://img.shields.io/badge/CodeChef-3%E2%98%85-5B4638?style=flat-square&logo=codechef&logoColor=white" alt="CodeChef 3 star">
