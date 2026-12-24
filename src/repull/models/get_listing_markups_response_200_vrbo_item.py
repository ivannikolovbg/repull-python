from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_markups_response_200_vrbo_item_fx import GetListingMarkupsResponse200VrboItemFx





T = TypeVar("T", bound="GetListingMarkupsResponse200VrboItem")



@_attrs_define
class GetListingMarkupsResponse200VrboItem:
    """ 
        Attributes:
            account_id (None | str | Unset): The Vrbo account this listing's Vrbo unit is on, as its handle `vrbo:{Vrbo
                account id}`. `null` until Vrbo's account id is captured for the sign-in.
            vrbo_listing_number (str | Unset): The Vrbo listing number this listing is linked to.
            markup_percent (float | None | Unset): Percent added to this listing's price on Vrbo. 5 = +5%; negative = below
                the listing's price. `null` = none. Other listings on the same Vrbo account have their own. Example: 5.
            channel_currency (None | str | Unset): The channel's currency — every price is read in it. `null` when not known
                (e.g. Vrbo). Example: EUR.
            fx (GetListingMarkupsResponse200VrboItemFx | Unset): FX conversion for this listing on this channel. Off unless
                `enabled`.
            listing_ids (list[str] | Unset): The listing this markup applies to — always just this listing, since a Vrbo
                markup is per listing.
     """

    account_id: None | str | Unset = UNSET
    vrbo_listing_number: str | Unset = UNSET
    markup_percent: float | None | Unset = UNSET
    channel_currency: None | str | Unset = UNSET
    fx: GetListingMarkupsResponse200VrboItemFx | Unset = UNSET
    listing_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_markups_response_200_vrbo_item_fx import GetListingMarkupsResponse200VrboItemFx
        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        vrbo_listing_number = self.vrbo_listing_number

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
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if vrbo_listing_number is not UNSET:
            field_dict["vrboListingNumber"] = vrbo_listing_number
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
        from ..models.get_listing_markups_response_200_vrbo_item_fx import GetListingMarkupsResponse200VrboItemFx
        d = dict(src_dict)
        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))


        vrbo_listing_number = d.pop("vrboListingNumber", UNSET)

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
        fx: GetListingMarkupsResponse200VrboItemFx | Unset
        if isinstance(_fx,  Unset):
            fx = UNSET
        else:
            fx = GetListingMarkupsResponse200VrboItemFx.from_dict(_fx)




        listing_ids = cast(list[str], d.pop("listingIds", UNSET))


        get_listing_markups_response_200_vrbo_item = cls(
            account_id=account_id,
            vrbo_listing_number=vrbo_listing_number,
            markup_percent=markup_percent,
            channel_currency=channel_currency,
            fx=fx,
            listing_ids=listing_ids,
        )


        get_listing_markups_response_200_vrbo_item.additional_properties = d
        return get_listing_markups_response_200_vrbo_item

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
