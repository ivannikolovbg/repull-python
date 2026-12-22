from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_billing_response_200_billable_type_0_by_listing_item_connectivity import GetBillingResponse200BillableType0ByListingItemConnectivity
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetBillingResponse200BillableType0ByListingItem")



@_attrs_define
class GetBillingResponse200BillableType0ByListingItem:
    """ 
        Attributes:
            listing_id (str | Unset):  Example: 34488.
            name (None | str | Unset):
            rooms (int | Unset):  Example: 4.
            connectivity (GetBillingResponse200BillableType0ByListingItemConnectivity | Unset): `ota` when the listing is
                connected to a booking channel (even if also to a PMS), `pms` when only a PMS connects it.
     """

    listing_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    rooms: int | Unset = UNSET
    connectivity: GetBillingResponse200BillableType0ByListingItemConnectivity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        rooms = self.rooms

        connectivity: str | Unset = UNSET
        if not isinstance(self.connectivity, Unset):
            connectivity = self.connectivity.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if name is not UNSET:
            field_dict["name"] = name
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if connectivity is not UNSET:
            field_dict["connectivity"] = connectivity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        rooms = d.pop("rooms", UNSET)

        _connectivity = d.pop("connectivity", UNSET)
        connectivity: GetBillingResponse200BillableType0ByListingItemConnectivity | Unset
        if isinstance(_connectivity,  Unset):
            connectivity = UNSET
        else:
            connectivity = GetBillingResponse200BillableType0ByListingItemConnectivity(_connectivity)




        get_billing_response_200_billable_type_0_by_listing_item = cls(
            listing_id=listing_id,
            name=name,
            rooms=rooms,
            connectivity=connectivity,
        )


        get_billing_response_200_billable_type_0_by_listing_item.additional_properties = d
        return get_billing_response_200_billable_type_0_by_listing_item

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
