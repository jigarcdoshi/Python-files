import asyncio
from collections.abc import AsyncIterator, Mapping
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class StockQuote:
    event_id: str
    symbol: str
    bid: float
    ask: float


def parse_quote(raw: Mapping[str, object]) -> StockQuote:
    try:
        event_id = raw["event_id"]
        symbol = raw["symbol"]
        bid = float(raw["bid"])
        ask = float(raw["ask"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"Malformed quote: {raw}") from exc

    if not isinstance(event_id, str) or not event_id:
        raise ValueError("event_id must be a non-empty string")
    if not isinstance(symbol, str) or not symbol:
        raise ValueError("symbol must be a non-empty string")
    if not isfinite(bid) or not isfinite(ask):
        raise ValueError("bid and ask must be finite numbers")
    if bid < 0 or ask < 0:
        raise ValueError("bid and ask cannot be negative")
    if bid > ask:
        raise ValueError("bid cannot be greater than ask")

    return StockQuote(event_id=event_id, symbol=symbol, bid=bid, ask=ask)


class EventDeduplicator:
    def __init__(self) -> None:
        self._processed: set[str] = set()
        self._in_progress: set[str] = set()

    def claim(self, event_id: str) -> bool:
        if event_id in self._processed or event_id in self._in_progress:
            return False
        self._in_progress.add(event_id)
        return True

    def mark_processed(self, event_id: str) -> None:
        self._in_progress.remove(event_id)
        self._processed.add(event_id)

    def release(self, event_id: str) -> None:
        self._in_progress.remove(event_id)


async def process_quote(quote: StockQuote) -> None:
    # Replace this with the application's downstream processing.
    print(
        f"Processed {quote.event_id}: {quote.symbol} "
        f"bid={quote.bid:.2f} ask={quote.ask:.2f}"
    )
    await asyncio.sleep(0)


async def consume_stream(
    stream_name: str,
    stream: AsyncIterator[Mapping[str, object]],
    deduplicator: EventDeduplicator,
) -> None:
    async for raw in stream:
        try:
            quote = parse_quote(raw)
        except ValueError as exc:
            print(f"{stream_name}: skipping invalid event: {exc}")
            continue

        if not deduplicator.claim(quote.event_id):
            print(f"{stream_name}: skipping duplicate {quote.event_id}")
            continue

        try:
            await process_quote(quote)
        except Exception:
            deduplicator.release(quote.event_id)
            raise
        else:
            deduplicator.mark_processed(quote.event_id)


async def mock_stream(
    events: list[Mapping[str, object]],
) -> AsyncIterator[Mapping[str, object]]:
    for event in events:
        await asyncio.sleep(0.01)
        yield event


async def main() -> None:
    stream_a = [
        {"event_id": "evt-001", "symbol": "AAPL", "bid": 189.10, "ask": 189.12},
        {"event_id": "evt-002", "symbol": "MSFT", "bid": 410.20, "ask": 410.25},
    ]
    stream_b = [
        {"event_id": "evt-001", "symbol": "AAPL", "bid": 189.10, "ask": 189.12},
        {"event_id": "evt-003", "symbol": "NVDA", "bid": 135.40, "ask": 135.45},
        {"event_id": "evt-004", "symbol": "TSLA", "bid": -1, "ask": 2},
    ]

    deduplicator = EventDeduplicator()
    await asyncio.gather(
        consume_stream("stream-a", mock_stream(stream_a), deduplicator),
        consume_stream("stream-b", mock_stream(stream_b), deduplicator),
    )


if __name__ == "__main__":
    asyncio.run(main())
