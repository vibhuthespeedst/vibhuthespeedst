### Hi, I'm Vibhu

Backend developer, data engineer and AI agent developer in Bengaluru, India.

At [314e Corporation](https://www.314e.com/) I work on healthcare data: an MCP server and an AI agent that write and check SQL, a knowledge graph of an EMR's data dictionary, and SQL and PL/SQL on Cerner Millennium mapped to FHIR. In my free time I fix bugs in open source, mostly in Go. Open to remote work.

[Portfolio](https://vibhuthespeedst.github.io) · [LinkedIn](https://www.linkedin.com/in/vibhu-mishra-61a261264) · vibhucr07@gmail.com

### Open source

23 merged pull requests so far, and 10 more in review.

| Project | Merged | What I fixed |
|---|---|---|
| [wso2/fhir-server](https://github.com/wso2/fhir-server/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged) | 13 | FHIR R4 conformance in search and writes: bad dates and numbers return 400 instead of wrong results, `LIKE` wildcards are escaped, an `If-None-Exist` that can't be evaluated no longer creates a duplicate, `_count=0`, paging links, `Prefer` and `Last-Modified` headers, XML parsing |
| [uutils/coreutils](https://github.com/uutils/coreutils/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged) | 4 | Filename quoting, base58 decoding, `od` size suffixes |
| [gophercloud/gophercloud](https://github.com/gophercloud/gophercloud/pulls?q=is%3Apr+author%3Avibhuthespeedst+is%3Amerged) | 4 | Timestamps on networking resources, URL-escaped tags, empty router names |
| [apache/iceberg-python](https://github.com/apache/iceberg-python/pull/4161) | 1 | Scans that select no columns now keep the table's row count |
| [openeverest/openeverest](https://github.com/openeverest/openeverest/pull/3494) | 1 | Restoring from another instance's backup now needs read access to it |

In review: [apache/datafusion](https://github.com/apache/datafusion/pull/27840), Infisical [go-sdk](https://github.com/Infisical/go-sdk/pull/82) and [kubernetes-operator](https://github.com/Infisical/kubernetes-operator/pull/148), OpenEverest [#3796](https://github.com/openeverest/openeverest/pull/3796) and [operator #995](https://github.com/openeverest/openeverest-operator/pull/995), [mariadb-operator](https://github.com/mariadb-operator/mariadb-operator/pulls?q=is%3Apr+author%3Avibhuthespeedst), and more in wso2/fhir-server and uutils.

### Projects

- **[repograph](https://github.com/vibhuthespeedst/repograph)** (Go): ask a Go repo what a change will affect. It builds a graph of functions, HTTP routes, tables and tests from the source.
- **[DataWiz](https://github.com/vibhuthespeedst/DataWiz)** (Python): a tool-calling agent for CSV and Excel files. Gemini calls pandas tools, so the numbers come from the data. [Live app](https://datawiz-kkttx4i4oy5w38jueeggo9.streamlit.app/)
- **[ICD-11 Clinical Coder](https://github.com/vibhuthespeedst/Code-Prediction)** (Python): codes clinical notes in any language. The model can only pick from a shortlist of WHO codes, and every pick is checked.
- **[Interop Mapper](https://github.com/vibhuthespeedst/fhir-mapper)** (Python, JS): an offline FHIR dictionary. Find where a field goes and how it changed between R4, R4B and R5.
- **[Crypto Market Data Pipeline](https://github.com/vibhuthespeedst/Crypto-Market-Data-Pipeline)** (team project): CoinGecko to Bronze, Silver and Gold Delta tables on Databricks.

### Tools I use

Go, Python, SQL (PL/SQL, T-SQL), TypeScript, Rust · PostgreSQL, Oracle, SQL Server, Snowflake · PySpark, Databricks, Airflow, Azure · MCP, RAG, LangChain, Gemini, Claude and OpenAI APIs

LeetCode 1809 · Codeforces Pupil · CodeChef 3★
