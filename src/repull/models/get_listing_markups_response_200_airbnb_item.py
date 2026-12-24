from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_markups_response_200_airbnb_item_fx import GetListingMarkupsResponse200AirbnbItemFx





T = TypeVar("T", bound="GetListingMarkupsResponse200AirbnbItem")



@_attrs_define
class GetListingMarkupsResponse200AirbnbItem:
    """ 
        Attributes:
            airbnb_id (str | Unset): Airbnb listing id.
            markup_percent (float | None | Unset): Percent added to the listing's price on Airbnb. 35 = +35%; negative =
                below the listing's price. `null` = none. Example: 35.
            channel_currency (None | str | Unset): The channel's currency — every price is read in it. `null` when not known
                (e.g. Vrbo). Example: EUR.
            fx (GetListingMarkupsResponse200AirbnbItemFx | Unset): FX conversion for this listing on this channel. Off
                unless `enabled`.
     """

    airbnb_id: str | Unset = UNSET
    markup_percent: float | None | Unset = UNSET
    channel_currency: None | str | Unset = UNSET
    fx: GetListingMarkupsResponse200AirbnbItemFx | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_markups_response_200_airbnb_item_fx import GetListingMarkupsResponse200AirbnbItemFx
        airbnb_id = self.airbnb_id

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if airbnb_id is not UNSET:
            field_dict["airbnbId"] = airbnb_id
        if markup_percent is not UNSET:
            field_dict["markupPercent"] = markup_percent
        if channel_currency is not UNSET:
            field_dict["channelCurrency"] = channel_currency
        if fx is not UNSET:
            field_dict["fx"] = fx

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_markups_response_200_airbnb_item_fx import GetListingMarkupsResponse200AirbnbItemFx
        d = dict(src_dict)
        airbnb_id = d.pop("airbnbId", UNSET)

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
        fx: GetListingMarkupsResponse200AirbnbItemFx | Unset
        if isinstance(_fx,  Unset):
            fx = UNSET
        else:
            fx = GetListingMarkupsResponse200AirbnbItemFx.from_dict(_fx)




        get_listing_markups_response_200_airbnb_item = cls(
            airbnb_id=airbnb_id,
            markup_percent=markup_percent,
            channel_currency=channel_currency,
            fx=fx,
        )


        get_listing_markups_response_200_airbnb_item.additional_properties = d
        return get_listing_markups_response_200_airbnb_item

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
