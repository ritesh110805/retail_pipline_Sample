# Architecture Diagram

```mermaid
flowchart TD
    A[Raw CSV Files] --> B[Load Module]
    B --> C[Data Validation]
    C --> D[Cleaning Module]
    D --> E[Merge Module]
    E --> F[SQLite Loader]
    E --> G[Visualization Module]
    E --> H[Logging Module]
    F --> I[retail_sales.db]
    G --> J[outputs/revenue_by_city.png]
    H --> K[outputs/retail_pipeline.log]
```
