\# AI Customer Support Triage



An AI-powered Tier-1 customer support assistant that classifies incoming queries, retrieves relevant answers from a knowledge base, evaluates retrieval confidence, and automatically escalates unsupported or low-confidence requests to a human support agent.



The project provides both a FastAPI backend and a Streamlit chat interface.



\## Features



\- Query classification using keyword-based category matching

\- Knowledge-base retrieval using TF-IDF vectorization

\- Cosine-similarity-based document ranking

\- Top-K relevant knowledge-base results

\- Confidence-based answer validation

\- Automatic human escalation for:

&#x20; - Out-of-scope queries

&#x20; - Empty queries

&#x20; - Queries with no relevant knowledge-base results

&#x20; - Low-confidence retrieval results

\- FastAPI REST API

\- Interactive Streamlit chat interface

\- Environment-variable based OpenAI API configuration

\- Automated test suite with pytest



\## Architecture



```text

&#x20;                        User

&#x20;                          |

&#x20;                          v

&#x20;                 +----------------+

&#x20;                 | Streamlit UI   |

&#x20;                 +----------------+

&#x20;                          |

&#x20;                          v

&#x20;                 +----------------+

&#x20;                 |  SupportAgent  |

&#x20;                 +----------------+

&#x20;                    /           \\

&#x20;                   /             \\

&#x20;                  v               v

&#x20;         +---------------+  +----------------------+

&#x20;         | Classifier    |  | Knowledge Retriever  |

&#x20;         +---------------+  +----------------------+

&#x20;                  |                  |

&#x20;                  |             TF-IDF + Cosine

&#x20;                  |               Similarity

&#x20;                  |                  |

&#x20;                  +--------+---------+

&#x20;                           |

&#x20;                           v

&#x20;                 Confidence Evaluation

&#x20;                      /           \\

&#x20;                     /             \\

&#x20;                    v               v

&#x20;              High Confidence   Low Confidence

&#x20;                    |               |

&#x20;                    v               v

&#x20;                 Answer          Escalate

