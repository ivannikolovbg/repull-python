from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_checkin_guide_body_check_in_out import UpdateExpediaListingCheckinGuideBodyCheckInOut
  from ..models.update_expedia_listing_checkin_guide_body_check_out import UpdateExpediaListingCheckinGuideBodyCheckOut





T = TypeVar("T", bound="UpdateExpediaListingCheckinGuideBody")



@_attrs_define
class UpdateExpediaListingCheckinGuideBody:
    """ 
        Attributes:
            check_in_out (UpdateExpediaListingCheckinGuideBodyCheckInOut | Unset):
            check_out (UpdateExpediaListingCheckinGuideBodyCheckOut | Unset):
     """

    check_in_out: UpdateExpediaListingCheckinGuideBodyCheckInOut | Unset = UNSET
    check_out: UpdateExpediaListingCheckinGuideBodyCheckOut | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_checkin_guide_body_check_in_out import UpdateExpediaListingCheckinGuideBodyCheckInOut
        from ..models.update_expedia_listing_checkin_guide_body_check_out import UpdateExpediaListingCheckinGuideBodyCheckOut
        check_in_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_in_out, Unset):
            check_in_out = self.check_in_out.to_dict()

        check_out: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check_out, Unset):
            check_out = self.check_out.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if check_in_out is not UNSET:
            field_dict["checkInOut"] = check_in_out
        if check_out is not UNSET:
            field_dict["checkOut"] = check_out

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_checkin_guide_body_check_in_out import UpdateExpediaListingCheckinGuideBodyCheckInOut
        from ..models.update_expedia_listing_checkin_guide_body_check_out import UpdateExpediaListingCheckinGuideBodyCheckOut
        d = dict(src_dict)
        _check_in_out = d.pop("checkInOut", UNSET)
        check_in_out: UpdateExpediaListingCheckinGuideBodyCheckInOut | Unset
        if isinstance(_check_in_out,  Unset):
            check_in_out = UNSET
        else:
            check_in_out = UpdateExpediaListingCheckinGuideBodyCheckInOut.from_dict(_check_in_out)




        _check_out = d.pop("checkOut", UNSET)
        check_out: UpdateExpediaListingCheckinGuideBodyCheckOut | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = UpdateExpediaListingCheckinGuideBodyCheckOut.from_dict(_check_out)




        update_expedia_listing_checkin_guide_body = cls(
            check_in_out=check_in_out,
            check_out=check_out,
        )


        update_expedia_listing_checkin_guide_body.additional_properties = d
        return update_expedia_listing_checkin_guide_body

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
