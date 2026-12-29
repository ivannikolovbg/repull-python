from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_bulk_verify_hotel_result_code import BookingBulkVerifyHotelResultCode
from ..models.booking_bulk_verify_hotel_result_missing_capabilities_item import BookingBulkVerifyHotelResultMissingCapabilitiesItem
from ..models.booking_bulk_verify_hotel_result_status import BookingBulkVerifyHotelResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BookingBulkVerifyHotelResult")



@_attrs_define
class BookingBulkVerifyHotelResult:
    """ What happened to one Hotel ID of a bulk claim.

        Attributes:
            hotel_id (str):  Example: 1234567.
            status (BookingBulkVerifyHotelResultStatus): `claimed`: connected to this workspace (also when it already was)
                and its rooms imported. `awaiting_designation`: the host has not picked our connectivity provider in the
                Booking.com Extranet yet; the Hotel ID is kept for 48 hours and connected automatically once Booking.com
                approves it. `property_already_connected`: another workspace holds it; nothing was written. `not_found`:
                Booking.com does not let us reach the property. `invalid_format`: not a Hotel ID. `error`: Booking.com failed;
                send this Hotel ID again later.
            message (str | Unset): Plain-words reason, on every status except `claimed`.
            code (BookingBulkVerifyHotelResultCode | Unset): On `error` only: the underlying failure.
            session_id (str | Unset): The Connect session this Hotel ID ran under. Use it with `GET
                /v1/connect/booking/rooms?sessionId=` and `POST /v1/connect/booking/map-rooms`. Absent on `invalid_format`.
                Example: cs_8gQrT2v9k3M4nLp7wJxYzAbCdEfGhIjKlMnOp.
            connection_id (str | Unset): `claimed` only: Repull id of the workspace's Booking.com connection. Example: 4812.
            hotel_name (None | str | Unset):
            hotel_type (None | str | Unset):
            country (None | str | Unset):
            city (None | str | Unset):
            missing_capabilities (list[BookingBulkVerifyHotelResultMissingCapabilitiesItem] | Unset): `claimed` only:
                capabilities Booking.com refused for this property, usually empty (see `BookingVerifyHotelResponse`).
            imported (bool | Unset): `claimed` only: whether the rooms import finished. `false`: the property is claimed but
                its rooms are not in Repull yet; send the same Hotel ID again to retry.
     """

    hotel_id: str
    status: BookingBulkVerifyHotelResultStatus
    message: str | Unset = UNSET
    code: BookingBulkVerifyHotelResultCode | Unset = UNSET
    session_id: str | Unset = UNSET
    connection_id: str | Unset = UNSET
    hotel_name: None | str | Unset = UNSET
    hotel_type: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    missing_capabilities: list[BookingBulkVerifyHotelResultMissingCapabilitiesItem] | Unset = UNSET
    imported: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        hotel_id = self.hotel_id

        status = self.status.value

        message = self.message

        code: str | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code.value


        session_id = self.session_id

        connection_id = self.connection_id

        hotel_name: None | str | Unset
        if isinstance(self.hotel_name, Unset):
            hotel_name = UNSET
        else:
            hotel_name = self.hotel_name

        hotel_type: None | str | Unset
        if isinstance(self.hotel_type, Unset):
            hotel_type = UNSET
        else:
            hotel_type = self.hotel_type

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        missing_capabilities: list[str] | Unset = UNSET
        if not isinstance(self.missing_capabilities, Unset):
            missing_capabilities = []
            for missing_capabilities_item_data in self.missing_capabilities:
                missing_capabilities_item = missing_capabilities_item_data.value
                missing_capabilities.append(missing_capabilities_item)



        imported = self.imported


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "hotelId": hotel_id,
            "status": status,
        })
        if message is not UNSET:
            field_dict["message"] = message
        if code is not UNSET:
            field_dict["code"] = code
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if hotel_name is not UNSET:
            field_dict["hotelName"] = hotel_name
        if hotel_type is not UNSET:
            field_dict["hotelType"] = hotel_type
        if country is not UNSET:
            field_dict["country"] = country
        if city is not UNSET:
            field_dict["city"] = city
        if missing_capabilities is not UNSET:
            field_dict["missingCapabilities"] = missing_capabilities
        if imported is not UNSET:
            field_dict["imported"] = imported

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hotel_id = d.pop("hotelId")

        status = BookingBulkVerifyHotelResultStatus(d.pop("status"))




        message = d.pop("message", UNSET)

        _code = d.pop("code", UNSET)
        code: BookingBulkVerifyHotelResultCode | Unset
        if isinstance(_code,  Unset):
            code = UNSET
        else:
            code = BookingBulkVerifyHotelResultCode(_code)




        session_id = d.pop("sessionId", UNSET)

        connection_id = d.pop("connectionId", UNSET)

        def _parse_hotel_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hotel_name = _parse_hotel_name(d.pop("hotelName", UNSET))


        def _parse_hotel_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hotel_type = _parse_hotel_type(d.pop("hotelType", UNSET))


        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))


        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        _missing_capabilities = d.pop("missingCapabilities", UNSET)
        missing_capabilities: list[BookingBulkVerifyHotelResultMissingCapabilitiesItem] | Unset = UNSET
        if _missing_capabilities is not UNSET:
            missing_capabilities = []
            for missing_capabilities_item_data in _missing_capabilities:
                missing_capabilities_item = BookingBulkVerifyHotelResultMissingCapabilitiesItem(missing_capabilities_item_data)



                missing_capabilities.append(missing_capabilities_item)


        imported = d.pop("imported", UNSET)

        booking_bulk_verify_hotel_result = cls(
            hotel_id=hotel_id,
            status=status,
            message=message,
            code=code,
            session_id=session_id,
            connection_id=connection_id,
            hotel_name=hotel_name,
            hotel_type=hotel_type,
            country=country,
            city=city,
            missing_capabilities=missing_capabilities,
            imported=imported,
        )


        booking_bulk_verify_hotel_result.additional_properties = d
        return booking_bulk_verify_hotel_result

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
