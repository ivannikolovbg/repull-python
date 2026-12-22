from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TransactionDetailsVrboType0")



@_attrs_define
class TransactionDetailsVrboType0:
    """ 
        Attributes:
            transaction_id (str | Unset): The line's id on the Vrbo ledger (the same as the row's `transactionId`).
            account_name (None | str | Unset):
            vrbo_listing_number (None | str | Unset):
            guest_name (None | str | Unset):
            upcoming_status (None | str | Unset): On a scheduled payout: Vrbo's status (`Scheduled`, `Blocked`, …).
            bank_destination (None | str | Unset): The bank account, as Vrbo shows it (masked).
            line_index (int | None | Unset):
            unavailable_fields (list[str] | Unset): What Vrbo's payout reports do not carry: the fee split per booking,
                taxes, the stay's nights and dates.
     """

    transaction_id: str | Unset = UNSET
    account_name: None | str | Unset = UNSET
    vrbo_listing_number: None | str | Unset = UNSET
    guest_name: None | str | Unset = UNSET
    upcoming_status: None | str | Unset = UNSET
    bank_destination: None | str | Unset = UNSET
    line_index: int | None | Unset = UNSET
    unavailable_fields: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        transaction_id = self.transaction_id

        account_name: None | str | Unset
        if isinstance(self.account_name, Unset):
            account_name = UNSET
        else:
            account_name = self.account_name

        vrbo_listing_number: None | str | Unset
        if isinstance(self.vrbo_listing_number, Unset):
            vrbo_listing_number = UNSET
        else:
            vrbo_listing_number = self.vrbo_listing_number

        guest_name: None | str | Unset
        if isinstance(self.guest_name, Unset):
            guest_name = UNSET
        else:
            guest_name = self.guest_name

        upcoming_status: None | str | Unset
        if isinstance(self.upcoming_status, Unset):
            upcoming_status = UNSET
        else:
            upcoming_status = self.upcoming_status

        bank_destination: None | str | Unset
        if isinstance(self.bank_destination, Unset):
            bank_destination = UNSET
        else:
            bank_destination = self.bank_destination

        line_index: int | None | Unset
        if isinstance(self.line_index, Unset):
            line_index = UNSET
        else:
            line_index = self.line_index

        unavailable_fields: list[str] | Unset = UNSET
        if not isinstance(self.unavailable_fields, Unset):
            unavailable_fields = self.unavailable_fields




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if transaction_id is not UNSET:
            field_dict["transactionId"] = transaction_id
        if account_name is not UNSET:
            field_dict["accountName"] = account_name
        if vrbo_listing_number is not UNSET:
            field_dict["vrboListingNumber"] = vrbo_listing_number
        if guest_name is not UNSET:
            field_dict["guestName"] = guest_name
        if upcoming_status is not UNSET:
            field_dict["upcomingStatus"] = upcoming_status
        if bank_destination is not UNSET:
            field_dict["bankDestination"] = bank_destination
        if line_index is not UNSET:
            field_dict["lineIndex"] = line_index
        if unavailable_fields is not UNSET:
            field_dict["unavailableFields"] = unavailable_fields

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        transaction_id = d.pop("transactionId", UNSET)

        def _parse_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_name = _parse_account_name(d.pop("accountName", UNSET))


        def _parse_vrbo_listing_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vrbo_listing_number = _parse_vrbo_listing_number(d.pop("vrboListingNumber", UNSET))


        def _parse_guest_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guest_name = _parse_guest_name(d.pop("guestName", UNSET))


        def _parse_upcoming_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        upcoming_status = _parse_upcoming_status(d.pop("upcomingStatus", UNSET))


        def _parse_bank_destination(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_destination = _parse_bank_destination(d.pop("bankDestination", UNSET))


        def _parse_line_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        line_index = _parse_line_index(d.pop("lineIndex", UNSET))


        unavailable_fields = cast(list[str], d.pop("unavailableFields", UNSET))


        transaction_details_vrbo_type_0 = cls(
            transaction_id=transaction_id,
            account_name=account_name,
            vrbo_listing_number=vrbo_listing_number,
            guest_name=guest_name,
            upcoming_status=upcoming_status,
            bank_destination=bank_destination,
            line_index=line_index,
            unavailable_fields=unavailable_fields,
        )


        transaction_details_vrbo_type_0.additional_properties = d
        return transaction_details_vrbo_type_0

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
