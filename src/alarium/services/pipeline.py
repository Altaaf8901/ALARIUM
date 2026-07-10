from dataclasses import dataclass
from datetime import datetime

from alarium.core.enums import DecisionAction
from alarium.core.models import (
    Decision,
    ExecutionReceipt,
    Forecast,
    MarketSnapshot,
    OrderRequest,
    PortfolioState,
)
from alarium.execution.paper import PaperExecutor
from alarium.services.decision_service import DecisionService


@dataclass(frozen=True)
class PipelineResult:
    decision: Decision
    order: OrderRequest | None
    receipt: ExecutionReceipt | None


class PaperTradingPipeline:
    def __init__(
        self,
        decision_service: DecisionService,
        paper_executor: PaperExecutor | None = None,
    ) -> None:
        self.decision_service = decision_service
        self.paper_executor = paper_executor or PaperExecutor()

    def run(
        self,
        *,
        market: MarketSnapshot,
        forecast: Forecast,
        portfolio: PortfolioState,
        as_of: datetime,
    ) -> PipelineResult:
        decision = self.decision_service.evaluate_value(
            market=market,
            forecast=forecast,
            portfolio=portfolio,
            as_of=as_of,
        )
        if decision.action != DecisionAction.BET:
            return PipelineResult(decision=decision, order=None, receipt=None)

        quote = next(
            (candidate for candidate in market.quotes if candidate.quote_id == decision.quote_id),
            None,
        )
        if (
            quote is None
            or decision.quote_id is None
            or decision.venue_id is None
            or decision.offered_decimal_odds is None
        ):
            raise RuntimeError("approved decision lost its execution quote")

        order = OrderRequest(
            decision_id=decision.decision_id,
            event_id=decision.event_id,
            contract_id=decision.contract_id,
            outcome_id=decision.outcome_id,
            quote_id=decision.quote_id,
            venue_id=decision.venue_id,
            requested_stake=decision.approved_stake,
            requested_decimal_odds=decision.offered_decimal_odds,
            submitted_at=as_of,
        )
        receipt = self.paper_executor.execute(order, quote)
        return PipelineResult(decision=decision, order=order, receipt=receipt)
