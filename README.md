<div align="center">

<img src="./assets/banner.svg" alt="Behzad Khokher: Backend Engineer, Go and AWS, Distributed Systems" width="100%" />

<br />

<a href="https://www.linkedin.com/in/behzad-khokher"><img src="https://img.shields.io/badge/LinkedIn-behzad--khokher-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a> <a href="https://github.com/gofiber"><img src="https://img.shields.io/badge/GoFiber-org%20member-00ADD8?style=flat-square&logo=go&logoColor=white" alt="GoFiber org member" /></a> <img src="https://img.shields.io/badge/Lahore%2C%20PK-remote%20·%20UK%2FUS%20hours-1f2937?style=flat-square" alt="Lahore, remote" />

</div>

<br />

I build **backend systems in Go**: integrations, workflow orchestration and services that stay up when traffic doesn't behave. About 4 years of production Go, a member of the **GoFiber** org, and the author of Fiber's **load-shedding middleware**. Next, I'm heading toward **systems research**: distributed systems, serverless and load management.

<br />

## Now

<img src="./assets/now.svg" alt="Now: Software Engineer at Alfred, a UK broadband platform" width="100%" />

At **Alfred** (UK broadband platform, remote), I build the integration layer to UK broadband providers including Fibre Cafe and Vodafone, the Ofcom-mandated **One Touch Switch** integration via Dotsco, and **AWS Step Functions** orchestration for customer journeys, including KCI workflows that keep customers informed through asynchronous, event-driven updates.

<br />

## Featured: Fiber `loadshed`

<img src="./assets/loadshed.svg" alt="loadshed: shed probability is 0 below the lower CPU threshold and rises linearly to 1 at the upper threshold" width="100%" />

I authored the **Load Shedding middleware** for [Fiber](https://github.com/gofiber/fiber) (40k+ stars). It samples CPU usage over an interval and, between a lower and an upper threshold, rejects requests with a probability that rises with load. Past the upper threshold it sheds everything. The server slows down gracefully instead of falling over. In stress testing, it **improved the request success rate by over 25%**.

<p>
  <a href="https://github.com/gofiber/contrib/tree/main/v3/loadshed"><img src="https://img.shields.io/badge/source-gofiber%2Fcontrib%2Fv3%2Floadshed-00ADD8?style=flat-square&logo=github" alt="source" /></a>
  <a href="https://docs.gofiber.io/contrib/loadshed"><img src="https://img.shields.io/badge/docs-docs.gofiber.io-0b1426?style=flat-square&logo=readthedocs&logoColor=white" alt="docs" /></a>
</p>

<br />

## Spotlight: version control for a no-code platform

<img src="./assets/vcs.svg" alt="Dittofi VCS: branch lanes, a pull request with a three-way merge conflict, and a content-hashed release tag" width="100%" />

At [**Dittofi**](https://www.dittofi.com) (UK no-code app builder), where I was a **Senior Software Engineer** on the core team, I led the design of a **Git-style version control system for visual apps**:

- **Branches and pull requests** over app components, with **3-way merge** and conflict tracking per component field (base / existing / incoming)
- **Release tags with content hashes**, and **async long-running operations** for merges and releases
- **Two-way GitHub sync** using HMAC-verified webhooks

I also moved code generation onto **AWS Step Functions + Lambda** (build times **~70% faster** with parallel execution) and migrated the monolithic Go backend to **DDD + Clean Architecture**.

<p align="center">
  <img src="./assets/dittofi-team.jpg" alt="The Dittofi team, including Behzad Khokher, Sr Software Engineer" width="620" /><br />
  <sub>The Dittofi team, as shown on <a href="https://www.dittofi.com">dittofi.com</a> (that's me, bottom left)</sub>
</p>

<br />

## Experience

<img src="./assets/timeline.svg" alt="Career timeline from 2023 to now" width="100%" />

| Role | Highlights |
|---|---|
| **Alfred** · Software Engineer · *Jul 2026 – now* | Provider integrations (Fibre Cafe, Vodafone), One Touch Switch via Dotsco, Step Functions customer journeys with event-driven KCI updates |
| [**Careem**](https://www.careem.com) · Software Engineer · *Feb – Jun 2026* | Production Go services for **Falcon**, Careem's micro-mobility data pipeline; mentored juniors on idiomatic Go and Clean Architecture |
| [**Dittofi**](https://www.dittofi.com) · Senior Software Engineer (Go) · *Oct 2024 – May 2025* | No-code VCS; DDD migration; Step Functions + Lambda codegen (~70% faster builds); query tuning with Performance Insights; validation and rule engines for generated code; Next.js deploys on ECS with service discovery and Caddy |
| **Devryx (Enxsys)** · Golang Engineer · *May 2023 – Oct 2024, May – Dec 2025* | Go APIs with GoFiber and Clean Architecture for fintech and e-commerce; Stripe integration (webhooks, idempotency); legacy refactors |
| [**GoFiber**](https://github.com/gofiber) · Open source · *Jan 2024 – now* | Org member; authored `contrib/loadshed`; merged a CORS feature into Fiber core |

<sub>BSCS, FAST-NUCES (2019 – 2023)</sub>

<br />

## Open source

| Merged | Pull request |
|---|---|
| Jan 2024 | [**gofiber/contrib #899**](https://github.com/gofiber/contrib/pull/899): Loadshed middleware, proportional request rejection based on probabilistic CPU load |
| Mar 2024 | [**gofiber/fiber #2908**](https://github.com/gofiber/fiber/pull/2908): CORS middleware support for `Access-Control-Allow-Private-Network` (Fiber core) |

<br />

## Activity

<img src="./assets/activity.svg" alt="GitHub contribution heatmap and contributions per year, 2023 to 2026" width="100%" />

<br />

## Stack

<p>
  <img src="https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white" alt="Go" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/SQL-336791?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL" />
  <br />
  <img src="https://img.shields.io/badge/GoFiber-00ACD7?style=for-the-badge&logo=go&logoColor=white" alt="GoFiber" />
  <img src="https://img.shields.io/badge/AWS%20Lambda-FF9900?style=for-the-badge&logo=awslambda&logoColor=white" alt="AWS Lambda" />
  <img src="https://img.shields.io/badge/Step%20Functions-E7157B?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS Step Functions" />
  <img src="https://img.shields.io/badge/ECS-FF9900?style=for-the-badge&logo=amazonecs&logoColor=white" alt="Amazon ECS" />
  <img src="https://img.shields.io/badge/RDS-527FFF?style=for-the-badge&logo=amazonrds&logoColor=white" alt="Amazon RDS" />
  <br />
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Terraform-844FBA?style=for-the-badge&logo=terraform&logoColor=white" alt="Terraform" />
  <img src="https://img.shields.io/badge/Caddy-1F88C0?style=for-the-badge&logo=caddy&logoColor=white" alt="Caddy" />
  <img src="https://img.shields.io/badge/CI%2FCD-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="CI/CD" />
</p>

**Practices:** Clean Architecture · DDD · REST · microservices · event-driven systems · webhooks

<br />

## Selected repos

| Repo | What it is |
|---|---|
| [**gofiber/contrib · loadshed**](https://github.com/gofiber/contrib/tree/main/v3/loadshed) | CPU-aware load-shedding middleware for Fiber (author) |
| [**cracking-the-go-interview**](https://github.com/Behzad-Khokher/cracking-the-go-interview) | Go interview prep: questions, answers and code examples |
| [**obvio-community-portal**](https://github.com/Behzad-Khokher/obvio-community-portal) | Traffic-safety community portal: Go/Gin backend, React + TypeScript frontend |
| [**Golang-HR-Backend-API**](https://github.com/Behzad-Khokher/Golang-HR-Backend-API) | HR backend REST API (users, channels, posts) on Fiber + PostgreSQL |

<br />

## What I'm exploring

- **Load management:** admission control and load shedding that adapt to more than one signal (CPU, latency, queue depth)
- **Serverless orchestration:** the cost and latency of workflow engines like Step Functions at scale
- **Distributed systems:** consistency, coordination and graceful degradation under partial failure
- **Systems for ML:** scheduling and serving infrastructure for ML workloads

I'm working toward a funded master's / PhD in systems. If you research in these areas, I'd love to talk.

<br />

## Contact

<a href="https://www.linkedin.com/in/behzad-khokher"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<!-- OPTIONAL (Behzad to decide): add an email badge here, e.g.
<a href="mailto:YOUR_EMAIL"><img src="https://img.shields.io/badge/Email-Say%20hi-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
-->
