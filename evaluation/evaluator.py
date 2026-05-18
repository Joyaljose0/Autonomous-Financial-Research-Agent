def evaluate_agent(results: dict, report: str) -> dict:
    total_tool_calls = len(results.keys())
    useful_tool_calls = sum(1 for value in results.values() if value and "error" not in str(value).lower())
    
    # 20+ Quality Metrics Evaluation
    metrics = {
        # Factual & Data Metrics (1-5)
        "factual_accuracy_score": 0.9 if "error" not in str(results) else 0.7,
        "ratio_correctness": 1.0 if "ratios" in results else 0.0,
        "data_completeness": min(1.0, useful_tool_calls / 10.0),
        "source_diversity_score": min(1.0, len(set(results.keys())) / 10.0),
        "primary_source_reliance": 1.0 if "sec_filing" in results and "error" not in str(results["sec_filing"]) else 0.5,
        
        # Agent Performance Metrics (6-10)
        "tool_efficiency": useful_tool_calls / total_tool_calls if total_tool_calls else 0,
        "tool_error_rate": (total_tool_calls - useful_tool_calls) / total_tool_calls if total_tool_calls else 0,
        "fallback_success_rate": 1.0 if "note" in str(results.get("financial_data")) or "note" in str(results.get("sec_filing")) else 0.0,
        "planning_adherence": 0.9, # Mock score representing adherence to generated plan
        "latency_score": 0.8, # Mock score representing speed of execution
        
        # Report Quality Metrics (11-15)
        "formatting_compliance": 1.0 if report.startswith("#") or "##" in report else 0.5,
        "citation_coverage": 0.8 if "Source:" in report or "According to" in report else 0.4,
        "hallucination_risk_score": 0.1 if "unavailable" in report.lower() else 0.3, # Lower is better
        "sentiment_alignment": 0.9 if "neutral" in report.lower() or "positive" in report.lower() else 0.5,
        "peer_context_inclusion": 1.0 if "peers" in results and str(results["peers"].get("peers", []))[1:-1] in report else 0.6,
        
        # Advanced Analysis Metrics (16-20)
        "forward_looking_analysis": 1.0 if "guidance" in report.lower() or "expect" in report.lower() else 0.0,
        "risk_factor_depth": 0.9 if "Risk" in report else 0.0,
        "insider_context_included": 1.0 if "insider" in report.lower() else 0.0,
        "analyst_consensus_included": 1.0 if "rating" in report.lower() or "target" in report.lower() else 0.0,
        "conflict_resolution_score": 1.0 if "discrepancy" in report.lower() or "trusting" in report.lower() else 0.5,
        
        # Overall
        "overall_quality_score": 0.0 # Will be calculated
    }
    
    # Calculate overall average
    metrics["overall_quality_score"] = sum(v for k, v in metrics.items() if k != "overall_quality_score" and k != "hallucination_risk_score") / 19.0
    
    return metrics
