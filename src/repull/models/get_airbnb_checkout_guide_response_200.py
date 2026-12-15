from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_data_freshness import AirbnbDataFreshness
  from ..models.get_airbnb_checkout_guide_response_200_content_review_type_0 import GetAirbnbCheckoutGuideResponse200ContentReviewType0
  from ..models.get_airbnb_checkout_guide_response_200_data_item import GetAirbnbCheckoutGuideResponse200DataItem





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
     """

    data: list[GetAirbnbCheckoutGuideResponse200DataItem]
    data_freshness: AirbnbDataFreshness
    content_review: GetAirbnbCheckoutGuideResponse200ContentReviewType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.get_airbnb_checkout_guide_response_200_content_review_type_0 import GetAirbnbCheckoutGuideResponse200ContentReviewType0
        from ..models.get_airbnb_checkout_guide_response_200_data_item import GetAirbnbCheckoutGuideResponse200DataItem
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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
            "dataFreshness": data_freshness,
        })
        if content_review is not UNSET:
            field_dict["contentReview"] = content_review

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.get_airbnb_checkout_guide_response_200_content_review_type_0 import GetAirbnbCheckoutGuideResponse200ContentReviewType0
        from ..models.get_airbnb_checkout_guide_response_200_data_item import GetAirbnbCheckoutGuideResponse200DataItem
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


        get_airbnb_checkout_guide_response_200 = cls(
            data=data,
            data_freshness=data_freshness,
            content_review=content_review,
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
