from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_airbnb_checkout_guide_response_200_requests_source import GetAirbnbCheckoutGuideResponse200RequestsSource
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_data_freshness import AirbnbDataFreshness
  from ..models.get_airbnb_checkout_guide_response_200_content_review_type_0 import GetAirbnbCheckoutGuideResponse200ContentReviewType0
  from ..models.get_airbnb_checkout_guide_response_200_data_item import GetAirbnbCheckoutGuideResponse200DataItem
  from ..models.get_airbnb_checkout_guide_response_200_lock_up import GetAirbnbCheckoutGuideResponse200LockUp
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetAirbnbCheckoutGuideResponse200")



@_attrs_define
class GetAirbnbCheckoutGuideResponse200:
    """ 
        Attributes:
            data (list[GetAirbnbCheckoutGuideResponse200DataItem]):
            data_freshness (AirbnbDataFreshness): Top-level freshness indicator for any DB-backed Airbnb read. Tells
                consumers WHY a column may be `null` or stale without sprinkling per-row error envelopes through the response.
                The endpoint always returns 200 + DB data; this field is the single signal for "should I prompt the user to
                reconnect / wait for sync?".

                A workspace can connect several Airbnb accounts, so the answer has two levels. `accounts[]` carries the verdict
                per account; the top-level fields aggregate it. Scope a request with `?account_id=` and `accounts[]` holds
                exactly that account, with the top-level fields mirroring it.
            content_review (GetAirbnbCheckoutGuideResponse200ContentReviewType0 | None | Unset): Airbnb's content review of
                this text (`null` when Airbnb has not reviewed it). Full detail: `GET /v1/channels/airbnb/listings/{id}/content-
                reviews`. See https://repull.dev/docs/channels/airbnb/content-review.
            requests_before_checkout (None | str | Unset): What the guest is asked to do before leaving, as one text. `null`
                when empty. Example: Please close all windows before you leave..
            lock_up (GetAirbnbCheckoutGuideResponse200LockUp | Unset): The "lock up" checkout step and its note. `detail` is
                `null` when there is no note or lock-up is off.
            requests_source (GetAirbnbCheckoutGuideResponse200RequestsSource | Unset): Where the request fields come from:
                `airbnb` = Repull's copy of Airbnb's current read (see `requestsSyncedAt`); `legacy_sync` = the listing has not
                been read on Airbnb's newer API yet, so the values come from the older sync (it has no local rules or quiet
                hours); `none` = no data yet. `?source=live` reads Airbnb now.
            requests_synced_at (datetime.datetime | None | Unset): When Repull last read these fields from Airbnb.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    data: list[GetAirbnbCheckoutGuideResponse200DataItem]
    data_freshness: AirbnbDataFreshness
    content_review: GetAirbnbCheckoutGuideResponse200ContentReviewType0 | None | Unset = UNSET
    requests_before_checkout: None | str | Unset = UNSET
    lock_up: GetAirbnbCheckoutGuideResponse200LockUp | Unset = UNSET
    requests_source: GetAirbnbCheckoutGuideResponse200RequestsSource | Unset = UNSET
    requests_synced_at: datetime.datetime | None | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.get_airbnb_checkout_guide_response_200_content_review_type_0 import GetAirbnbCheckoutGuideResponse200ContentReviewType0
        from ..models.get_airbnb_checkout_guide_response_200_data_item import GetAirbnbCheckoutGuideResponse200DataItem
        from ..models.get_airbnb_checkout_guide_response_200_lock_up import GetAirbnbCheckoutGuideResponse200LockUp
        from ..models.import_notice import ImportNotice
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)



        data_freshness = self.data_freshness.to_dict()

        content_review: dict[str, Any] | None | Unset
        if isinstance(self.content_review, Unset):
            content_review = UNSET
        elif isinstance(self.content_review, GetAirbnbCheckoutGuideResponse200ContentReviewType0):
            content_review = self.content_review.to_dict()
        else:
            content_review = self.content_review

        requests_before_checkout: None | str | Unset
        if isinstance(self.requests_before_checkout, Unset):
            requests_before_checkout = UNSET
        else:
            requests_before_checkout = self.requests_before_checkout

        lock_up: dict[str, Any] | Unset = UNSET
        if not isinstance(self.lock_up, Unset):
            lock_up = self.lock_up.to_dict()

        requests_source: str | Unset = UNSET
        if not isinstance(self.requests_source, Unset):
            requests_source = self.requests_source.value


        requests_synced_at: None | str | Unset
        if isinstance(self.requests_synced_at, Unset):
            requests_synced_at = UNSET
        elif isinstance(self.requests_synced_at, datetime.datetime):
            requests_synced_at = self.requests_synced_at.isoformat()
        else:
            requests_synced_at = self.requests_synced_at

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
            "dataFreshness": data_freshness,
        })
        if content_review is not UNSET:
            field_dict["contentReview"] = content_review
        if requests_before_checkout is not UNSET:
            field_dict["requestsBeforeCheckout"] = requests_before_checkout
        if lock_up is not UNSET:
            field_dict["lockUp"] = lock_up
        if requests_source is not UNSET:
            field_dict["requestsSource"] = requests_source
        if requests_synced_at is not UNSET:
            field_dict["requestsSyncedAt"] = requests_synced_at
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.get_airbnb_checkout_guide_response_200_content_review_type_0 import GetAirbnbCheckoutGuideResponse200ContentReviewType0
        from ..models.get_airbnb_checkout_guide_response_200_data_item import GetAirbnbCheckoutGuideResponse200DataItem
        from ..models.get_airbnb_checkout_guide_response_200_lock_up import GetAirbnbCheckoutGuideResponse200LockUp
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in (_data):
            data_item = GetAirbnbCheckoutGuideResponse200DataItem.from_dict(data_item_data)



            data.append(data_item)


        data_freshness = AirbnbDataFreshness.from_dict(d.pop("dataFreshness"))




        def _parse_content_review(data: object) -> GetAirbnbCheckoutGuideResponse200ContentReviewType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                content_review_type_0 = GetAirbnbCheckoutGuideResponse200ContentReviewType0.from_dict(data)



                return content_review_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetAirbnbCheckoutGuideResponse200ContentReviewType0 | None | Unset, data)

        content_review = _parse_content_review(d.pop("contentReview", UNSET))


        def _parse_requests_before_checkout(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requests_before_checkout = _parse_requests_before_checkout(d.pop("requestsBeforeCheckout", UNSET))


        _lock_up = d.pop("lockUp", UNSET)
        lock_up: GetAirbnbCheckoutGuideResponse200LockUp | Unset
        if isinstance(_lock_up,  Unset):
            lock_up = UNSET
        else:
            lock_up = GetAirbnbCheckoutGuideResponse200LockUp.from_dict(_lock_up)




        _requests_source = d.pop("requestsSource", UNSET)
        requests_source: GetAirbnbCheckoutGuideResponse200RequestsSource | Unset
        if isinstance(_requests_source,  Unset):
            requests_source = UNSET
        else:
            requests_source = GetAirbnbCheckoutGuideResponse200RequestsSource(_requests_source)




        def _parse_requests_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requests_synced_at_type_0 = isoparse(data)



                return requests_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        requests_synced_at = _parse_requests_synced_at(d.pop("requestsSyncedAt", UNSET))


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_airbnb_checkout_guide_response_200 = cls(
            data=data,
            data_freshness=data_freshness,
            content_review=content_review,
            requests_before_checkout=requests_before_checkout,
            lock_up=lock_up,
            requests_source=requests_source,
            requests_synced_at=requests_synced_at,
            import_notice=import_notice,
        )


        get_airbnb_checkout_guide_response_200.additional_properties = d
        return get_airbnb_checkout_guide_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
