from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.promotion_input_channel import PromotionInputChannel
from ..models.promotion_type import PromotionType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.promotion_rules import PromotionRules





T = TypeVar("T", bound="PromotionCreateRequest")



@_attrs_define
class PromotionCreateRequest:
    """ 
        Attributes:
            channel (PromotionInputChannel):
            type_ (PromotionType): The same idea on every channel shares a type: `mobile` is Airbnb’s mobile-only discount,
                Booking.com’s mobile rate or Expedia’s mobile deal; `new_listing` is Airbnb’s new listing promotion or
                Booking.com’s new property deal. `top_rated_guests` is Airbnb only; `campaign` is Booking.com only; `deal`,
                `last_minute` and `early_booker` are Booking.com’s basic / last-minute / early booker deals and Expedia’s basic,
                last-minute (days) or same-day (hours), and early booking deals — on Expedia a `deal` with `rules.audience:
                subscribers` is its member-only deal and with `packages` its package deal. `country` is Booking.com’s country
                rate, or an Expedia international deal (read-only). `custom` (Airbnb Custom promotion) is read-only.
            name (str | Unset): Booking.com and Expedia (required there; no "_"); only you see it.
            discount_percent (int | Unset): Booking.com and Expedia (1–75) — Airbnb sets its own rates. Limits per type are
                in the catalog. On an Expedia member-only deal it is the Blue tier (`rules.memberTiers`).
            rules (PromotionRules | Unset): Which rules a type supports depends on the channel — see the catalog.
            rate_plan_ids (list[str] | Unset): Expedia only: the rate plans the promotion covers (`GET
                /v1/listings/{id}/rate-plans`). Omitted: every rate plan of the property.
            hotel_id (str | Unset): Booking.com: required when the listing has a room on more than one property (see
                `properties` in the catalog).
     """

    channel: PromotionInputChannel
    type_: PromotionType
    name: str | Unset = UNSET
    discount_percent: int | Unset = UNSET
    rules: PromotionRules | Unset = UNSET
    rate_plan_ids: list[str] | Unset = UNSET
    hotel_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.promotion_rules import PromotionRules
        channel = self.channel.value

        type_ = self.type_.value

        name = self.name

        discount_percent = self.discount_percent

        rules: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = self.rules.to_dict()

        rate_plan_ids: list[str] | Unset = UNSET
        if not isinstance(self.rate_plan_ids, Unset):
            rate_plan_ids = self.rate_plan_ids



        hotel_id = self.hotel_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "type": type_,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if rules is not UNSET:
            field_dict["rules"] = rules
        if rate_plan_ids is not UNSET:
            field_dict["ratePlanIds"] = rate_plan_ids
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.promotion_rules import PromotionRules
        d = dict(src_dict)
        channel = PromotionInputChannel(d.pop("channel"))




        type_ = PromotionType(d.pop("type"))




        name = d.pop("name", UNSET)

        discount_percent = d.pop("discountPercent", UNSET)

        _rules = d.pop("rules", UNSET)
        rules: PromotionRules | Unset
        if isinstance(_rules,  Unset):
            rules = UNSET
        else:
            rules = PromotionRules.from_dict(_rules)




        rate_plan_ids = cast(list[str], d.pop("ratePlanIds", UNSET))


        hotel_id = d.pop("hotelId", UNSET)

        promotion_create_request = cls(
            channel=channel,
            type_=type_,
            name=name,
            discount_percent=discount_percent,
            rules=rules,
            rate_plan_ids=rate_plan_ids,
            hotel_id=hotel_id,
        )


        promotion_create_request.additional_properties = d
        return promotion_create_request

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
