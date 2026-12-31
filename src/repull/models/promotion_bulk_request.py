from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.promotion_bulk_request_action import PromotionBulkRequestAction
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.promotion_blackout_dates_change import PromotionBlackoutDatesChange
  from ..models.promotion_input import PromotionInput
  from ..models.promotion_update_request import PromotionUpdateRequest





T = TypeVar("T", bound="PromotionBulkRequest")



@_attrs_define
class PromotionBulkRequest:
    """ 
        Attributes:
            listing_ids (list[int]): Repull listing ids. The ids as reads return them (strings such as `"12345"`) are
                accepted too.
            action (PromotionBulkRequestAction): `update`: change each listing’s running promotion of that channel and type
                — with `changes` (the fields of `PATCH /v1/listings/{id}/promotions/{promotionId}`, e.g. a Booking.com deal’s
                `discountPercent` or `rules`), or with `blackoutDates` (Airbnb top-rated guests or mobile-only). Expedia: `add`
                creates the promotion once per Expedia property (it belongs to the property) and answers it for each of that
                property’s listings; `remove` pauses the property’s running promotions of that type and audience.
            promotion (PromotionInput):
            changes (PromotionUpdateRequest | Unset):
            blackout_dates (PromotionBlackoutDatesChange | Unset): Airbnb top-rated guests and mobile-only discounts:
                blackout dates to add and remove, YYYY-MM-DD. Send alone. 30 per calendar year; from today, up to 2 years ahead.
     """

    listing_ids: list[int]
    action: PromotionBulkRequestAction
    promotion: PromotionInput
    changes: PromotionUpdateRequest | Unset = UNSET
    blackout_dates: PromotionBlackoutDatesChange | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.promotion_blackout_dates_change import PromotionBlackoutDatesChange
        from ..models.promotion_input import PromotionInput
        from ..models.promotion_update_request import PromotionUpdateRequest
        listing_ids = self.listing_ids



        action = self.action.value

        promotion = self.promotion.to_dict()

        changes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.changes, Unset):
            changes = self.changes.to_dict()

        blackout_dates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.blackout_dates, Unset):
            blackout_dates = self.blackout_dates.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingIds": listing_ids,
            "action": action,
            "promotion": promotion,
        })
        if changes is not UNSET:
            field_dict["changes"] = changes
        if blackout_dates is not UNSET:
            field_dict["blackoutDates"] = blackout_dates

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.promotion_blackout_dates_change import PromotionBlackoutDatesChange
        from ..models.promotion_input import PromotionInput
        from ..models.promotion_update_request import PromotionUpdateRequest
        d = dict(src_dict)
        listing_ids = cast(list[int], d.pop("listingIds"))


        action = PromotionBulkRequestAction(d.pop("action"))




        promotion = PromotionInput.from_dict(d.pop("promotion"))




        _changes = d.pop("changes", UNSET)
        changes: PromotionUpdateRequest | Unset
        if isinstance(_changes,  Unset):
            changes = UNSET
        else:
            changes = PromotionUpdateRequest.from_dict(_changes)




        _blackout_dates = d.pop("blackoutDates", UNSET)
        blackout_dates: PromotionBlackoutDatesChange | Unset
        if isinstance(_blackout_dates,  Unset):
            blackout_dates = UNSET
        else:
            blackout_dates = PromotionBlackoutDatesChange.from_dict(_blackout_dates)




        promotion_bulk_request = cls(
            listing_ids=listing_ids,
            action=action,
            promotion=promotion,
            changes=changes,
            blackout_dates=blackout_dates,
        )


        promotion_bulk_request.additional_properties = d
        return promotion_bulk_request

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
