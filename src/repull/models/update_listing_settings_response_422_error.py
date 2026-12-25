from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_listing_settings_response_422_error_code import UpdateListingSettingsResponse422ErrorCode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_listing_settings_response_422_error_channels import UpdateListingSettingsResponse422ErrorChannels





T = TypeVar("T", bound="UpdateListingSettingsResponse422Error")



@_attrs_define
class UpdateListingSettingsResponse422Error:
    """ 
        Attributes:
            code (UpdateListingSettingsResponse422ErrorCode):
            message (str):
            fix (str):
            docs_url (str):
            request_id (str):
            field (str | Unset): `invalid_params` only: the field that is wrong.
            channels (UpdateListingSettingsResponse422ErrorChannels | Unset): `settings_not_applied` only: per channel, what
                was rejected and why.
     """

    code: UpdateListingSettingsResponse422ErrorCode
    message: str
    fix: str
    docs_url: str
    request_id: str
    field: str | Unset = UNSET
    channels: UpdateListingSettingsResponse422ErrorChannels | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_listing_settings_response_422_error_channels import UpdateListingSettingsResponse422ErrorChannels
        code = self.code.value

        message = self.message

        fix = self.fix

        docs_url = self.docs_url

        request_id = self.request_id

        field = self.field

        channels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = self.channels.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "message": message,
            "fix": fix,
            "docs_url": docs_url,
            "request_id": request_id,
        })
        if field is not UNSET:
            field_dict["field"] = field
        if channels is not UNSET:
            field_dict["channels"] = channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_listing_settings_response_422_error_channels import UpdateListingSettingsResponse422ErrorChannels
        d = dict(src_dict)
        code = UpdateListingSettingsResponse422ErrorCode(d.pop("code"))




        message = d.pop("message")

        fix = d.pop("fix")

        docs_url = d.pop("docs_url")

        request_id = d.pop("request_id")

        field = d.pop("field", UNSET)

        _channels = d.pop("channels", UNSET)
        channels: UpdateListingSettingsResponse422ErrorChannels | Unset
        if isinstance(_channels,  Unset):
            channels = UNSET
        else:
            channels = UpdateListingSettingsResponse422ErrorChannels.from_dict(_channels)




        update_listing_settings_response_422_error = cls(
            code=code,
            message=message,
            fix=fix,
            docs_url=docs_url,
            request_id=request_id,
            field=field,
            channels=channels,
        )


        update_listing_settings_response_422_error.additional_properties = d
        return update_listing_settings_response_422_error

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
