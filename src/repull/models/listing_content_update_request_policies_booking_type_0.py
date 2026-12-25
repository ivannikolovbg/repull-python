from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.listing_content_update_request_policies_booking_type_0_advance_booking_type_0 import ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0





T = TypeVar("T", bound="ListingContentUpdateRequestPoliciesBookingType0")



@_attrs_define
class ListingContentUpdateRequestPoliciesBookingType0:
    """ Booking.com-only policy overrides, applied to every Booking.com property the listing is mapped to. Airbnb and the
    other channels keep following the fields above.

        Attributes:
            allows_pets (bool | None | Unset): `false` keeps pets — and the pet fee — off Booking.com while `allowsPets`
                stays true for Airbnb and the other channels. The next Booking.com publish sets the property to "pets not
                allowed" and removes any pet fee (`PETFEE`) from it. `true` allows pets on Booking.com only. `null` clears the
                override, so Booking.com follows `allowsPets` again.
            advance_booking (ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0 | None | Unset): How far
                ahead guests can book on Booking.com. `minHours`: at least this many hours before arrival (0 to 8640).
                `maxDays`: at most this many days ahead (1 to 360, Booking.com's limit). A field you leave out keeps its value;
                `null` in a field clears it; `advanceBooking: null` clears both, so Booking.com follows the listing's Airbnb
                settings again. Sent by the next `POST /v1/listings/{id}/publish/booking` and kept by every calendar push after
                it. To change it on Booking.com right away without a publish, use `PATCH /v1/listings/{id}/settings` with
                `channels.booking.advanceNotice` / `bookingWindow`: same stored value, pushed on its own.
            copy_fees (bool | None | Unset): `false` stops copying the listing's fees (cleaning fee, pet fee) to the
                Booking.com property, for a property whose charges you manage elsewhere. `true` or `null` copies them again on
                the next Booking.com publish. Same setting as `copy_fees` when the property was created.
     """

    allows_pets: bool | None | Unset = UNSET
    advance_booking: ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0 | None | Unset = UNSET
    copy_fees: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_content_update_request_policies_booking_type_0_advance_booking_type_0 import ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0
        allows_pets: bool | None | Unset
        if isinstance(self.allows_pets, Unset):
            allows_pets = UNSET
        else:
            allows_pets = self.allows_pets

        advance_booking: dict[str, Any] | None | Unset
        if isinstance(self.advance_booking, Unset):
            advance_booking = UNSET
        elif isinstance(self.advance_booking, ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0):
            advance_booking = self.advance_booking.to_dict()
        else:
            advance_booking = self.advance_booking

        copy_fees: bool | None | Unset
        if isinstance(self.copy_fees, Unset):
            copy_fees = UNSET
        else:
            copy_fees = self.copy_fees


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if allows_pets is not UNSET:
            field_dict["allowsPets"] = allows_pets
        if advance_booking is not UNSET:
            field_dict["advanceBooking"] = advance_booking
        if copy_fees is not UNSET:
            field_dict["copyFees"] = copy_fees

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_content_update_request_policies_booking_type_0_advance_booking_type_0 import ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0
        d = dict(src_dict)
        def _parse_allows_pets(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_pets = _parse_allows_pets(d.pop("allowsPets", UNSET))


        def _parse_advance_booking(data: object) -> ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                advance_booking_type_0 = ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0.from_dict(data)



                return advance_booking_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListingContentUpdateRequestPoliciesBookingType0AdvanceBookingType0 | None | Unset, data)

        advance_booking = _parse_advance_booking(d.pop("advanceBooking", UNSET))


        def _parse_copy_fees(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        copy_fees = _parse_copy_fees(d.pop("copyFees", UNSET))


        listing_content_update_request_policies_booking_type_0 = cls(
            allows_pets=allows_pets,
            advance_booking=advance_booking,
            copy_fees=copy_fees,
        )


        listing_content_update_request_policies_booking_type_0.additional_properties = d
        return listing_content_update_request_policies_booking_type_0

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
