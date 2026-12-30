from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_catalog_response_data_channels_item_derived_kinds_item import RatePlanCatalogResponseDataChannelsItemDerivedKindsItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_catalog_response_data_channels_item_derived_adjust_percent import RatePlanCatalogResponseDataChannelsItemDerivedAdjustPercent





T = TypeVar("T", bound="RatePlanCatalogResponseDataChannelsItemDerived")



@_attrs_define
class RatePlanCatalogResponseDataChannelsItemDerived:
    """ Expedia: how its derived plans work.

        Attributes:
            kinds (list[RatePlanCatalogResponseDataChannelsItemDerivedKindsItem] | Unset):
            adjust_percent (RatePlanCatalogResponseDataChannelsItemDerivedAdjustPercent | Unset):
            adjust_amount (bool | Unset): false: no fixed-amount derived plan.
            follows_restrictions (bool | Unset):
            follows_closed (bool | Unset):
            shared_discount (str | Unset):
            available (bool | None | Unset): Whether Partner Central offers linked (derived) plans on this listing's room
                type right now; false on properties where it answers its sheet with an error (create is `422
                derived_not_available`), null when it could not be checked.
            reason (str | Unset): Set when `available` is false or null.
     """

    kinds: list[RatePlanCatalogResponseDataChannelsItemDerivedKindsItem] | Unset = UNSET
    adjust_percent: RatePlanCatalogResponseDataChannelsItemDerivedAdjustPercent | Unset = UNSET
    adjust_amount: bool | Unset = UNSET
    follows_restrictions: bool | Unset = UNSET
    follows_closed: bool | Unset = UNSET
    shared_discount: str | Unset = UNSET
    available: bool | None | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_catalog_response_data_channels_item_derived_adjust_percent import RatePlanCatalogResponseDataChannelsItemDerivedAdjustPercent
        kinds: list[str] | Unset = UNSET
        if not isinstance(self.kinds, Unset):
            kinds = []
            for kinds_item_data in self.kinds:
                kinds_item = kinds_item_data.value
                kinds.append(kinds_item)



        adjust_percent: dict[str, Any] | Unset = UNSET
        if not isinstance(self.adjust_percent, Unset):
            adjust_percent = self.adjust_percent.to_dict()

        adjust_amount = self.adjust_amount

        follows_restrictions = self.follows_restrictions

        follows_closed = self.follows_closed

        shared_discount = self.shared_discount

        available: bool | None | Unset
        if isinstance(self.available, Unset):
            available = UNSET
        else:
            available = self.available

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if kinds is not UNSET:
            field_dict["kinds"] = kinds
        if adjust_percent is not UNSET:
            field_dict["adjustPercent"] = adjust_percent
        if adjust_amount is not UNSET:
            field_dict["adjustAmount"] = adjust_amount
        if follows_restrictions is not UNSET:
            field_dict["followsRestrictions"] = follows_restrictions
        if follows_closed is not UNSET:
            field_dict["followsClosed"] = follows_closed
        if shared_discount is not UNSET:
            field_dict["sharedDiscount"] = shared_discount
        if available is not UNSET:
            field_dict["available"] = available
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_catalog_response_data_channels_item_derived_adjust_percent import RatePlanCatalogResponseDataChannelsItemDerivedAdjustPercent
        d = dict(src_dict)
        _kinds = d.pop("kinds", UNSET)
        kinds: list[RatePlanCatalogResponseDataChannelsItemDerivedKindsItem] | Unset = UNSET
        if _kinds is not UNSET:
            kinds = []
            for kinds_item_data in _kinds:
                kinds_item = RatePlanCatalogResponseDataChannelsItemDerivedKindsItem(kinds_item_data)



                kinds.append(kinds_item)


        _adjust_percent = d.pop("adjustPercent", UNSET)
        adjust_percent: RatePlanCatalogResponseDataChannelsItemDerivedAdjustPercent | Unset
        if isinstance(_adjust_percent,  Unset):
            adjust_percent = UNSET
        else:
            adjust_percent = RatePlanCatalogResponseDataChannelsItemDerivedAdjustPercent.from_dict(_adjust_percent)




        adjust_amount = d.pop("adjustAmount", UNSET)

        follows_restrictions = d.pop("followsRestrictions", UNSET)

        follows_closed = d.pop("followsClosed", UNSET)

        shared_discount = d.pop("sharedDiscount", UNSET)

        def _parse_available(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        available = _parse_available(d.pop("available", UNSET))


        reason = d.pop("reason", UNSET)

        rate_plan_catalog_response_data_channels_item_derived = cls(
            kinds=kinds,
            adjust_percent=adjust_percent,
            adjust_amount=adjust_amount,
            follows_restrictions=follows_restrictions,
            follows_closed=follows_closed,
            shared_discount=shared_discount,
            available=available,
            reason=reason,
        )


        rate_plan_catalog_response_data_channels_item_derived.additional_properties = d
        return rate_plan_catalog_response_data_channels_item_derived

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
