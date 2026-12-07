from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booking_content_facility_state import BookingContentFacilityState
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_content_facility_instances_item import BookingContentFacilityInstancesItem





T = TypeVar("T", bound="BookingContentFacility")



@_attrs_define
class BookingContentFacility:
    """ One Booking.com facility. `facilityId` is Booking.com's own facility id (the same ids `POST
    /v1/channels/booking/content` with `type: "facilities"` takes). With `room_id`, items carry `roomFacilityId` instead
    of `facilityId`.

        Attributes:
            facility_id (str | Unset): Booking.com facility id, e.g. `109` (Air conditioning). Property facilities only.
            room_facility_id (str | Unset): Booking.com room facility id. Room facilities only (`room_id` sent).
            state (BookingContentFacilityState | Unset): `PRESENT` when the property has it. Extranet-connected properties
                list only facilities that are present.
            name (None | str | Unset): English name, as Booking.com shows it. Extranet-connected properties only.
            category (None | str | Unset): Booking.com facility group, e.g. `Safety & security`. Extranet-connected
                properties only.
            instances (list[BookingContentFacilityInstancesItem] | Unset): Booking.com's per-instance details, when it sends
                them. Official connection only.
     """

    facility_id: str | Unset = UNSET
    room_facility_id: str | Unset = UNSET
    state: BookingContentFacilityState | Unset = UNSET
    name: None | str | Unset = UNSET
    category: None | str | Unset = UNSET
    instances: list[BookingContentFacilityInstancesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_content_facility_instances_item import BookingContentFacilityInstancesItem
        facility_id = self.facility_id

        room_facility_id = self.room_facility_id

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value


        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        instances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.instances, Unset):
            instances = []
            for instances_item_data in self.instances:
                instances_item = instances_item_data.to_dict()
                instances.append(instances_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if facility_id is not UNSET:
            field_dict["facilityId"] = facility_id
        if room_facility_id is not UNSET:
            field_dict["roomFacilityId"] = room_facility_id
        if state is not UNSET:
            field_dict["state"] = state
        if name is not UNSET:
            field_dict["name"] = name
        if category is not UNSET:
            field_dict["category"] = category
        if instances is not UNSET:
            field_dict["instances"] = instances

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_content_facility_instances_item import BookingContentFacilityInstancesItem
        d = dict(src_dict)
        facility_id = d.pop("facilityId", UNSET)

        room_facility_id = d.pop("roomFacilityId", UNSET)

        _state = d.pop("state", UNSET)
        state: BookingContentFacilityState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = BookingContentFacilityState(_state)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        _instances = d.pop("instances", UNSET)
        instances: list[BookingContentFacilityInstancesItem] | Unset = UNSET
        if _instances is not UNSET:
            instances = []
            for instances_item_data in _instances:
                instances_item = BookingContentFacilityInstancesItem.from_dict(instances_item_data)



                instances.append(instances_item)


        booking_content_facility = cls(
            facility_id=facility_id,
            room_facility_id=room_facility_id,
            state=state,
            name=name,
            category=category,
            instances=instances,
        )


        booking_content_facility.additional_properties = d
        return booking_content_facility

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
