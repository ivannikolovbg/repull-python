from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_markups_response_200_expedia_item_fx import GetListingMarkupsResponse200ExpediaItemFx





T = TypeVar("T", bound="GetListingMarkupsResponse200ExpediaItem")



@_attrs_define
class GetListingMarkupsResponse200ExpediaItem:
    """ 
        Attributes:
            property_id (str | Unset): Expedia property id (Partner Central).
            markup_percent (float | None | Unset): Percent added on Expedia, for every listing on this property. Example:
                25.
            channel_currency (None | str | Unset): The channel's currency — every price is read in it. `null` when not known
                (e.g. Vrbo). Example: EUR.
            fx (GetListingMarkupsResponse200ExpediaItemFx | Unset): FX conversion for this listing on this channel. Off
                unless `enabled`.
            listing_ids (list[str] | Unset): Listings in this workspace priced through this property — all share this
                markup.
     """

    property_id: str | Unset = UNSET
    markup_percent: float | None | Unset = UNSET
    channel_currency: None | str | Unset = UNSET
    fx: GetListingMarkupsResponse200ExpediaItemFx | Unset = UNSET
    listing_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_markups_response_200_expedia_item_fx import GetListingMarkupsResponse200ExpediaItemFx
        property_id = self.property_id

        markup_percent: float | None | Unset
        if isinstance(self.markup_percent, Unset):
            markup_percent = UNSET
        else:
            markup_percent = self.markup_percent

        channel_currency: None | str | Unset
        if isinstance(self.channel_currency, Unset):
            channel_currency = UNSET
        else:
            channel_currency = self.channel_currency

        fx: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fx, Unset):
            fx = self.fx.to_dict()

        listing_ids: list[str] | Unset = UNSET
        if not isinstance(self.listing_ids, Unset):
            listing_ids = self.listing_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if markup_percent is not UNSET:
            field_dict["markupPercent"] = markup_percent
        if channel_currency is not UNSET:
            field_dict["channelCurrency"] = channel_currency
        if fx is not UNSET:
            field_dict["fx"] = fx
        if listing_ids is not UNSET:
            field_dict["listingIds"] = listing_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_markups_response_200_expedia_item_fx import GetListingMarkupsResponse200ExpediaItemFx
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        def _parse_markup_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        markup_percent = _parse_markup_percent(d.pop("markupPercent", UNSET))


        def _parse_channel_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_currency = _parse_channel_currency(d.pop("channelCurrency", UNSET))


        _fx = d.pop("fx", UNSET)
        fx: GetListingMarkupsResponse200ExpediaItemFx | Unset
        if isinstance(_fx,  Unset):
            fx = UNSET
        else:
            fx = GetListingMarkupsResponse200ExpediaItemFx.from_dict(_fx)




        listing_ids = cast(list[str], d.pop("listingIds", UNSET))


        get_listing_markups_response_200_expedia_item = cls(
            property_id=property_id,
            markup_percent=markup_percent,
            channel_currency=channel_currency,
            fx=fx,
            listing_ids=listing_ids,
        )


        get_listing_markups_response_200_expedia_item.additional_properties = d
        return get_listing_markups_response_200_expedia_item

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
