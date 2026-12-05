<a href="mailto:vibhucr07@gmail.com"><img src="assets/cover.svg" width="100%" alt="Vibhu Mishra, collected fixes, volume 1, 2026: pull requests merged into wso2/fhir-server, uutils/coreutils, gophercloud, apache/iceberg-python and openeverest. Correspondence: vibhucr07@gmail.com"></a>

I'm a backend developer and data engineer in Bengaluru, open to remote work. At [314e Corporation](https://www.314e.com/) I build AI agents on healthcare data: an MCP server and an agent that write and check SQL, and a knowledge graph of an EMR's data dictionary. Outside work I fix bugs in other people's open source projects: <!-- counts -->23 of my pull requests are merged so far, in wso2/fhir-server, uutils/coreutils, gophercloud, apache/iceberg-python and openeverest, and 10 more are under review.<!-- /counts -->

**[Email me](mailto:vibhucr07@gmail.com)** &nbsp;·&nbsp; [Portfolio](https://vibhuthespeedst.github.io) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/vibhu-mishra-61a261264) &nbsp;·&nbsp; [Every merged PR](https://github.com/search?q=author%3Avibhuthespeedst+is%3Apr+is%3Amerged+-user%3Arajeshrajeshrajesh+-user%3Avibhuthespeedst&type=pullrequests)

### Projects

- **[repograph](https://github.com/vibhuthespeedst/repograph)** · Go CLI · asks a Go repo what a change will affect: routes, callers, tables and tests
- **[DataWiz](https://github.com/vibhuthespeedst/DataWiz)** · Python AI agent · Gemini calls pandas tools, so answers about a CSV come from the data
- **[ICD-11 Clinical Coder](https://github.com/vibhuthespeedst/Code-Prediction)** · Python LLM pipeline · codes clinical notes in any language from a checked shortlist of WHO codes
- **[Interop Mapper](https://github.com/vibhuthespeedst/fhir-mapper)** · Python and JavaScript · an offline FHIR dictionary, R4 to R5
- **[Crypto Market Data Pipeline](https://github.com/vibhuthespeedst/Crypto-Market-Data-Pipeline)** · PySpark team project · CoinGecko data into Bronze, Silver and Gold Delta tables

<details>
<summary><b>Full contents</b>: what each merged pull request fixed, and what is under review</summary>
<br>

**[wso2/fhir-server](https://github.com/wso2/fhir-server/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged)** (Go): FHIR R4 conformance in search and writes. Bad dates and numbers return 400 instead of wrong results, `LIKE` wildcards are escaped, an `If-None-Exist` that can't be evaluated no longer creates a duplicate, plus `_count=0`, paging links, `Prefer` and `Last-Modified` headers and XML parsing.

**[uutils/coreutils](https://github.com/uutils/coreutils/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged)** (Rust): filename quoting, base58 decoding, `od` size suffixes.

**[gophercloud](https://github.com/gophercloud/gophercloud/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged)** (Go): timestamps on networking resources, URL-escaped tags, empty router names.

**[apache/iceberg-python](https://github.com/apache/iceberg-python/pull/4161)** (Python): scans that select no columns keep the table's row count.

**[openeverest](https://github.com/openeverest/openeverest/pull/3494)** (Go): restoring from another instance's backup needs read access to it.

**Under review:** [apache/datafusion #27840](https://github.com/apache/datafusion/pull/27840), [openeverest-operator #995](https://github.com/openeverest/openeverest-operator/pull/995), [openeverest #3796](https://github.com/openeverest/openeverest/pull/3796), Infisical [go-sdk #82](https://github.com/Infisical/go-sdk/pull/82) and [kubernetes-operator #148](https://github.com/Infisical/kubernetes-operator/pull/148), [mariadb-operator #2012](https://github.com/mariadb-operator/mariadb-operator/pull/2012) and [#2005](https://github.com/mariadb-operator/mariadb-operator/pull/2005), [wso2/fhir-server #130](https://github.com/wso2/fhir-server/pull/130) and [#127](https://github.com/wso2/fhir-server/pull/127), [uutils/coreutils #15851](https://github.com/uutils/coreutils/pull/15851).

</details>

<sub>Go, Python, SQL (PL/SQL, T-SQL), TypeScript, Rust · PostgreSQL, Oracle, SQL Server, Snowflake · PySpark, Databricks, Airflow, Azure · MCP, RAG, LangChain · [LeetCode](https://leetcode.com/vib_) 1809 · [Codeforces](https://codeforces.com/profile/zeus75) Pupil · CodeChef 3★</sub>
